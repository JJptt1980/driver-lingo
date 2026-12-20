# 客語：微軟沒有，改用客委會「臺灣客語語音資料庫」語音合成（speech.hakka.gov.tw，四縣腔男聲；非會員每天 1000 字）
import json,urllib.request,sys,subprocess
S=["你好，請問你係叫車个人客無？",
"係愛去這隻地址，係毋係？",
"愛出發了，安全帶愛縛好喔。",
"到位了。",
"落車前看一下，東西毋好放忒喔。",
"承蒙你，祝你今晡日歡歡喜喜！",
"按等這粒鈕仔，再將門推開。"]
out=sys.argv[1] if len(sys.argv)>1 else "www/audio"
for i,t in enumerate(S):
  body={"input":{"text":t,"textType":"characters"},"voice":{"model":"broncitts","languageCode":"hak-xi-TW","name":"hak-xi-TW-vs2-M01"},
        "audioConfig":{"speakingRate":1},"outputConfig":{"streamMode":0,"shortPauseDuration":150,"longPauseDuration":300}}
  r=urllib.request.Request("https://speech.hakka.gov.tw/TTS/Synthesize",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
  try: b=urllib.request.urlopen(r,timeout=60).read()
  except Exception as e: print(i,'失敗',e); continue
  raw=f"{out}/hak-{i}.raw"; open(raw,'wb').write(b)
  kind=subprocess.run(['file','-b',raw],capture_output=True,text=True).stdout.strip()
  mp3=f"{out}/hak-{i}.mp3"
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i',raw,'-ac','1','-b:a','64k',mp3])
  subprocess.run(['rm',raw])
  d=[l for l in subprocess.run(['afinfo',mp3],capture_output=True,text=True).stdout.splitlines() if 'duration' in l]
  print(i,len(b),kind[:40],d)
