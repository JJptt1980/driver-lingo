# 台語：微軟沒有，改用意傳科技台語合成（hapsing.ithuan.tw），用台羅拼音送出比較準
import urllib.parse,urllib.request,sys,subprocess,os
S=["Lí hó, tshiánn-mn̄g lí kám sī kiò-tshia ê lâng-kheh?",
"Beh khì tsit ê tē-tsí, tio̍h--bô?",
"Beh tshut-huat--ah, an-tsuân-tài ài pa̍k hōo hó--ooh.",
"Kàu-uī--ah.",
"Lo̍h-tshia tsìng-tsîng khuànn--tsi̍t-ē, mi̍h-kiānn mài bē-kì-tit the̍h--ooh.",
"To-siā, tsiok lí kin-á-ji̍t huann-huann-hí-hí!",
"Kā liú-á tshi̍h-tiâu--leh, tsiah kā mn̂g sak--khui."]
out=sys.argv[1] if len(sys.argv)>1 else "www/audio"
for i,t in enumerate(S):
  u="https://hapsing.ithuan.tw/bangtsam?taibun="+urllib.parse.quote(t)
  try:
    b=urllib.request.urlopen(u,timeout=60).read()
  except Exception as e: print(i,'失敗',e); continue
  p=f"{out}/nan-{i}.mp3"; open(p,'wb').write(b)
  d=subprocess.run(['afinfo',p],capture_output=True,text=True).stdout
  print(i,len(b),[l for l in d.splitlines() if 'duration' in l])
