#!/usr/bin/env python3
"""Upload one video to YouTube from a job file. Secrets come from the environment; nothing secret is printed."""
import json, os, sys, urllib.request, urllib.parse, urllib.error
job = json.load(open(sys.argv[1]))
def post(url, data, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method='POST')
    return urllib.request.urlopen(req, timeout=120)
try:
    tok = json.load(post('https://oauth2.googleapis.com/token', urllib.parse.urlencode(dict(
        client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'],
        refresh_token=os.environ['YT_REFRESH_TOKEN'], grant_type='refresh_token')).encode()))['access_token']
except urllib.error.HTTPError as e:
    print('TOKEN ERROR', e.code, e.read().decode()[:400]); sys.exit(2)
if job.get('channel_update'):
    H = {'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'}
    def call(method, url, body=None):
        rq = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, headers=H, method=method)
        try: return json.load(urllib.request.urlopen(rq, timeout=120))
        except urllib.error.HTTPError as e: print('API ERROR', method, url[:90], e.code, e.read().decode()[:300]); return None
    ch = call('GET', 'https://www.googleapis.com/youtube/v3/channels?part=snippet,brandingSettings,status&mine=true')
    c = ch['items'][0]; print('CURRENT channel', c['snippet'].get('title'), c['id'], 'country=', c['snippet'].get('country'), 'lang=', c['brandingSettings']['channel'].get('defaultLanguage'), 'desc_len=', len(c['brandingSettings']['channel'].get('description', '')), 'isLinked/long=', c['status'].get('longUploadsStatus'))
    cu = job['channel_update']; b = c['brandingSettings']
    b['channel'].update({k: v for k, v in cu.items() if v})
    r = call('PUT', 'https://www.googleapis.com/youtube/v3/channels?part=brandingSettings', dict(id=c['id'], brandingSettings=b))
    if r: print('CHANNEL UPDATED country=', r['brandingSettings']['channel'].get('country'), 'lang=', r['brandingSettings']['channel'].get('defaultLanguage'))
    for vid in job.get('videos', []):
        v = call('GET', 'https://www.googleapis.com/youtube/v3/videos?part=snippet&id=' + vid['id'])
        if not v or not v['items']: continue
        sn = v['items'][0]['snippet']; sn.update(vid['snippet'])
        r = call('PUT', 'https://www.googleapis.com/youtube/v3/videos?part=snippet', dict(id=vid['id'], snippet=dict(title=sn['title'], description=sn['description'], tags=sn.get('tags', []), categoryId=sn['categoryId'], defaultLanguage=sn.get('defaultLanguage'), defaultAudioLanguage=sn.get('defaultAudioLanguage'))))
        if r: print('VIDEO UPDATED', vid['id'], r['snippet'].get('defaultLanguage'), r['snippet'].get('defaultAudioLanguage'))
    sys.exit(0)
if job.get('update_id'):  # change the privacy / schedule of a video that is already uploaded (no file needed)
    st = dict(privacyStatus=job.get('privacy', 'private'), selfDeclaredMadeForKids=False)
    if job.get('publish_at'): st['publishAt'] = job['publish_at']
    req = urllib.request.Request('https://www.googleapis.com/youtube/v3/videos?part=status', data=json.dumps(dict(id=job['update_id'], status=st)).encode(),
                                 headers={'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'}, method='PUT')
    try:
        out = json.load(urllib.request.urlopen(req, timeout=120))
    except urllib.error.HTTPError as e:
        print('UPDATE ERROR', e.code, e.read().decode()[:600]); sys.exit(4)
    print('UPDATED id=%s privacy=%s publishAt=%s' % (out['id'], out['status']['privacyStatus'], out['status'].get('publishAt'))); sys.exit(0)
path = job.get('video_path')
if job.get('video_url'):
    path = '/tmp/video.mp4'; urllib.request.urlretrieve(job['video_url'], path)
size = os.path.getsize(path); print('video', path, size, 'bytes')
meta = dict(snippet=dict(title=job['title'][:100], description=job.get('description', ''), tags=job.get('tags', []), categoryId=str(job.get('category', 24))),
            status=dict(privacyStatus=job.get('privacy', 'private'), selfDeclaredMadeForKids=False))
if job.get('publish_at'):  # scheduled publish: YouTube needs privacy 'private' plus an RFC3339 publishAt time
    meta['status']['privacyStatus'] = 'private'; meta['status']['publishAt'] = job['publish_at']
auth = {'Authorization': 'Bearer ' + tok}
try:
    r = post('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', json.dumps(meta).encode(),
             dict(auth, **{'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)}))
    loc = r.headers['Location']
    req = urllib.request.Request(loc, data=open(path, 'rb'), headers=dict(auth, **{'Content-Type': 'video/mp4', 'Content-Length': str(size)}), method='PUT')
    out = json.load(urllib.request.urlopen(req, timeout=3600))
except urllib.error.HTTPError as e:
    print('UPLOAD ERROR', e.code, e.read().decode()[:600]); sys.exit(3)
print('UPLOADED id=%s privacy=%s publishAt=%s url=https://youtu.be/%s' % (out['id'], out['status']['privacyStatus'], out['status'].get('publishAt'), out['id']))
print('channel', out['snippet'].get('channelTitle'), out['snippet'].get('channelId'))
if job.get('thumbnail'):
    try:
        tb = open(job['thumbnail'], 'rb').read()
        rq = urllib.request.Request('https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=' + out['id'], data=tb, headers=dict(auth, **{'Content-Type': 'image/jpeg', 'Content-Length': str(len(tb))}), method='POST')
        urllib.request.urlopen(rq, timeout=120); print('THUMBNAIL set')
    except urllib.error.HTTPError as e:
        print('THUMBNAIL ERROR', e.code, e.read().decode()[:400])
