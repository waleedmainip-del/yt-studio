#!/usr/bin/env python3
"""Public repo, private video: the runner makes a one-time key pair, publishes only the public half, waits for the video encrypted to it,
decrypts it in /tmp and removes the helper branches. The video never sits in the repository in the clear."""
import hashlib, json, os, subprocess, sys, time
job = json.load(open(sys.argv[1]))
if not job.get('encrypted'): sys.exit(0)
rid = os.environ['GITHUB_RUN_ID']; repo = os.environ['GITHUB_REPOSITORY']; url = 'https://x-access-token:%s@github.com/%s.git' % (os.environ['TOKEN'], repo)
K = '/tmp/k'; os.makedirs(K, exist_ok=True); os.chmod(K, 0o700)
R = lambda a, **kw: subprocess.run(a, check=True, **kw)
R(['openssl', 'genpkey', '-algorithm', 'RSA', '-pkeyopt', 'rsa_keygen_bits:3072', '-out', K + '/priv.pem'], stderr=subprocess.DEVNULL)
os.makedirs('/tmp/pub', exist_ok=True); R(['openssl', 'pkey', '-in', K + '/priv.pem', '-pubout', '-out', '/tmp/pub/pub.pem'])
G = ['git', '-c', 'user.name=github-actions[bot]', '-c', 'user.email=41898283+github-actions[bot]@users.noreply.github.com']
R(['git', 'init', '-q'], cwd='/tmp/pub'); R(['git', 'checkout', '-q', '-b', 'k'], cwd='/tmp/pub'); R(['git', 'add', '-A'], cwd='/tmp/pub'); R(G + ['commit', '-qm', 'one-time public key'], cwd='/tmp/pub')
R(['git', 'push', '-q', '--force', url, 'HEAD:refs/heads/upload-key/' + rid], cwd='/tmp/pub'); print('public key published, waiting for the encrypted video', flush=True)
ok = False
for i in range(150):
    time.sleep(8)
    out = subprocess.run(['git', 'ls-remote', url, 'refs/heads/upload-enc/' + rid], capture_output=True, text=True).stdout.strip()
    if out: ok = True; break
if not ok: print('TIMEOUT: no encrypted video arrived'); sys.exit(5)
os.makedirs('/tmp/enc', exist_ok=True); R(['git', 'init', '-q'], cwd='/tmp/enc'); R(['git', 'fetch', '-q', '--depth', '1', url, 'refs/heads/upload-enc/' + rid], cwd='/tmp/enc'); R(['git', 'checkout', '-q', 'FETCH_HEAD'], cwd='/tmp/enc')
R(['openssl', 'pkeyutl', '-decrypt', '-inkey', K + '/priv.pem', '-pkeyopt', 'rsa_padding_mode:oaep', '-pkeyopt', 'rsa_oaep_md:sha256', '-in', '/tmp/enc/key.enc', '-out', K + '/aes.key'])
R(['openssl', 'enc', '-d', '-aes-256-ctr', '-pbkdf2', '-pass', 'file:' + K + '/aes.key', '-in', '/tmp/enc/video.enc', '-out', '/tmp/video.mp4'])
h = hashlib.sha256(open('/tmp/video.mp4', 'rb').read()).hexdigest(); print('decrypted', os.path.getsize('/tmp/video.mp4'), 'bytes, sha256 ok =', h == job.get('sha256'), flush=True)
for b in ('upload-key/', 'upload-enc/'): subprocess.run(['git', 'push', '-q', url, '--delete', 'refs/heads/' + b + rid], cwd='/tmp/pub')
subprocess.run(['rm', '-rf', K, '/tmp/enc'])
if h != job.get('sha256'): sys.exit(6)
