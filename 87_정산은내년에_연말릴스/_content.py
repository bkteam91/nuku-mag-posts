# 내용 원본 → content_reel.json. 고친 뒤: python _content.py && python ../../_작업스크립트/_make_reel.py . --tone bright
import json,os
H=os.path.dirname(os.path.abspath(__file__)); P=5
def chat(page,label,head,msgs,steps,**k):
    return [dict(type="chat",page=[page,P],toplabel=label,head=head,msgs=msgs,show=n,dur=d,**k) for n,d in steps]
S=[dict(type="hook",head=["「정산은","<em>내년에 드릴게요」</em>"],sub="여기에 「네 ^^」라고만 하면 안 되는 이유",
  img="../_커버이미지/아트/연말정산_패딩곁눈질.png",imgstyle="full",imgpos="center 0%",imgzoom=1.35,imgshift=90,fitmax=104,
  kickcat="No.4.png",hookblue=True,script="on set with nuku",dur=2.4)]
S+=chat(2,"납품한 날",["겨우 보냈더니","<em>마지막 한 방</em>"],
 [["D","12월 30일"],["R","최종_진짜최종_3.mp4"],["L","고생하셨어요 🙏"],["L","정산은 내년에 드릴게요~"],["R","네 ^^"],["T","내년 언제요"]],
 [(2,1.1),(3,0.9),(4,1.5),(5,0.9),(6,1.6)])
S+=[dict(type="table",page=[3,P],toplabel="12월에 끝낸 일, 1월에 입금",head=["돈은 내년에 받아도","<em>소득은 올해 거예요</em>"],cols=["받는 방식","챙길 날짜"],
  rows=[["3.3% 떼고","<em>내년 5월</em> 종합소득세 신고<br>홈택스에 몇 년 소득인지 확인"],["세금계산서","발급은 <em>1월 11일(월)</em>까지<br>부가세는 <em>1월 25일(월)</em>까지"]],
  note="<b style='color:#fff;font-size:42px'>세금계산서는 잔금이 안 들어와도<br>부가세를 먼저 내요.</b><br><br>일을 끝낸 날 기준이 원칙 · 소득세법 시행령 제48조<br>계약 조건과 과세 유형에 따라 달라요 · 국세상담센터 126",dur=6.8)]
S+=chat(4,"그래서 이렇게 답장해요",["「네 ^^」 대신","<em>날짜를 적어요</em>"],
 [["L","정산은 내년에 드릴게요~"],["R","네, 1월 15일 입금으로<br>알고 있을게요"],["R","세금계산서는 12월 날짜로<br>보내드릴게요"],["L","넵 15일에 드릴게요"]],
 [(1,0.8),(2,1.7),(3,1.6),(4,2.6)],sub="이 답장은 저장해 뒀다가 그대로 쓰세요.")
S+=chat(5,"그리고 1월",["날짜를 적어 두면","<em>물어보기 쉬워요</em>"],
 [["D","1월 18일 월요일"],["R","15일 입금 예정이었는데<br>확인 부탁드려요 ㅎㅎ"],["L","앗 바로 보낼게요!"],["D","🔔 입금 알림"],["T","올해는 시작이 좋다"]],
 [(2,1.7),(3,1.1),(4,0.8),(5,2.0)])
cap="""「정산은 내년에 드릴게요」 들으면 이 답장부터 보내세요 🧾

#영상편집 #프리랜서 #정산 #연말 #세금계산서 #누쿠 #nuku"""
json.dump(dict(theme="night",issue=dict(kicker="12월에 납품했다면",handle="@nuku.mag",caption=cap),slides=S,durations=dict(xfade=0.16)),
 open(os.path.join(H,"content_reel.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
