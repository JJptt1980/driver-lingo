# 用 edge-tts（微軟真人感語音）先錄好每一句，放 www/audio/<lang>-<i>.mp3
# 有 {name}/{dest} 的句子錄「沒填名字目的地」的通用版（GENERIC）
import re,subprocess,sys,json,os
src=open('www/data.js',encoding='utf8').read()
V={'en-US':'en-US-AndrewNeural','en-GB':'en-GB-OliverNeural','ja':'ja-JP-KeitaNeural','ko':'ko-KR-InJoonNeural','vi':'vi-VN-NamMinhNeural','es':'es-ES-AlvaroNeural','pt':'pt-PT-DuarteNeural','de':'de-DE-ChristophNeural','fr':'fr-FR-YvesNeural','yue':'zh-HK-WanLungNeural','fil':'fil-PH-AngeloNeural','th':'th-TH-NiwatNeural','id':'id-ID-ArdiNeural'}
ALT={'vi':'vi-VN-HoaiMyNeural'}
GENERIC={'en-US-1':'Are you my passenger? Going to this address?','en-GB-1':'Going to this address?',
 'ja-0':'ご予約のお客様ですか？お待ちしておりました。','ko-0':'안녕하세요. 예약하신 분 맞으시죠?',
 'vi-0':'Anh/Chị là khách đặt xe phải không ạ?','vi-1':'Mình đi đến địa chỉ này đúng không ạ?',
 'es-1':'¿Es usted el pasajero? ¿Vamos a esta dirección?','pt-1':'É o passageiro? Vamos para esta morada?',
 'de-1':'Sind Sie der Fahrgast? Zu dieser Adresse?','fr-1':'Vous êtes le passager ? On va à cette adresse ?'}
EDGE=os.environ['EDGE']
for lid,body in re.findall(r"\{id:'([^']+)'.*?s:\[(.*?)\]\]\}",src,re.S):
  sents=re.findall(r"\['((?:[^'\\]|\\.)*)','",body)
  for i,t in enumerate(sents):
    t=t.replace("\\'","'"); k=f'{lid}-{i}'
    if '{' in t: t=GENERIC[k]
    t=t.replace('Anh/Chị','Anh').replace('anh/chị','anh')
    out=f'www/audio/{k}.mp3'
    if os.path.exists(out) and os.path.getsize(out)>3000: continue
    import time
    for n in range(4):
      v=V[lid] if n<2 else ALT.get(lid,V[lid])
      if subprocess.run([EDGE,'--voice',v,'--rate','-5%','--text',t,'--write-media',out],capture_output=True).returncode==0: break
      time.sleep(3)
    else: print('失敗',k); continue
    print(k,t)
