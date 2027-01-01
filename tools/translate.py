"""Builds app.en.js from app.js (Thai). Run after every change to app.js: python3 tools/translate.py"""
import re
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
T='''บันทึกไว้ในเครื่องนี้|Saved on this device
บันทึกไว้ในบัญชี Claude ของคุณพ่อ เปิดจากเครื่องอื่นด้วยบัญชีเดียวกันได้|Saved in the owner’s Claude account
โจทย์ชั้นเชิง และเล่นกับคอมพิวเตอร์|Tactics puzzles and games against the computer
หัวข้อ Year 7 และจับเวลา 60 วินาที|Year 7 topics and a 60-second drill
คำศัพท์ ไวยากรณ์ อ่าน และ Short pitch|Vocabulary, grammar, reading and short pitch
Science, Geography, History และการ์ดของตัวเอง|Science, Geography, History and your own cards
ฝึกจบหนึ่งรอบ อัศวินเดินหน้าหนึ่งช่อง ครบ 8 ช่องได้เป็นควีน|Finish a round to move one square. Reach square 8 to become a queen.
สัปดาห์นี้เดินแล้ว ${n} จาก 8 ช่อง อีก ${6-n} ช่องผ่านด่าน|This week: ${n} of 8 squares. ${6-n} more to reach the goal.
ผ่านด่านแล้ว เดินมา ${n} ช่อง อีก ${8-n} ช่องได้เป็นควีน|Goal reached with ${n} squares. ${8-n} more to become a queen.
ครบ 8 ช่องแล้ว ไนท์ได้เลื่อนขั้นเป็นควีน|All 8 squares done. The knight is now a queen!
<br>สัปดาห์นี้ ${c(k)} รอบ|<br>Rounds this week: ${c(k)}
การบ้าน เลยกำหนด ${late}|Homework: ${late} late
การบ้านค้าง ${o.length}|Homework: ${o.length} to do
'การบ้าน'|'Homework'
ข้อที่พลาด ${m} ข้อ|Mistakes to fix: ${m}
ยังไม่มีข้อที่พลาด|No mistakes to fix
'แนะนำ':'เริ่ม'|'Try this':'Start'
ถูก ${Math.round(x.ok/x.n*100)}% จาก ${x.n} ข้อ|${Math.round(x.ok/x.n*100)}% correct, ${x.n} answered
ยังไม่เคยฝึก|Not tried yet
ข้อ ${i+1} จาก ${first}|Question ${i+1} of ${first}
ข้อ ${i+1} จาก ${l.length}|Puzzle ${i+1} of ${l.length}
aria-label="ลบ"|aria-label="Delete"
data-n="ok">ตอบ<|data-n="ok">Enter<
style="grid-column:span 4">ตอบ<|style="grid-column:span 4">Enter<
ยังไม่ใช่ ลองตรวจทานอีกครั้ง|Not yet. Check it once more.
เช็กเครื่องหมายบวกลบ ลำดับการคิด หน่วย และทศนิยม|Look at the signs, the order of operations, the units and the decimal point.
ok?'ถูกต้อง':second?'แก้ถูกแล้ว':it.opts?'ยังไม่ใช่':'คำตอบคือ '|ok?'Correct':second?'Good fix':it.opts?'Not quite':'The answer is '
'ข้อต่อไป':'ดูผล'|'Next':'See result'
'ถูกหมดทุกข้อ':r>=.7?'ทำได้ดี':'รอบนี้ได้รู้ว่าต้องทบทวนอะไร'|'Perfect round':r>=.7?'Well done':'Now you know what to review'
อัศวินเดินมาถึงช่องที่ ${w} ของสัปดาห์นี้${ok<n?' ข้อที่พลาดกลับมาทบทวนได้จากหน้าแรก':''}|The knight is on square ${w} this week.${ok<n?' You can fix your mistakes from the home screen.':''}
กลับไปดูกระดาน|Back to the board
id="ag">อีกรอบ|id="ag">Play again
'ข้อที่พลาด'|'Fix mistakes'
ไม่มีข้อค้างแล้ว|Nothing left to fix.
พจน์ถัดไป พจน์ที่หาย และ nth term|Next term, missing term and nth term.
แต่ละพจน์เปลี่ยนไป ${f(d)}|Each term changes by ${f(d)}
ผลต่างคือ ${f(t[1])}|The difference is ${f(t[1])}
\\nแทน n = ${n} ได้ |\\nWhen n = ${n}, this is 
แทน n = ${n}|Substitute n = ${n}
พจน์แรก: |First term: 
แต่ละพจน์คูณด้วย ${r}|Each term is multiplied by ${r}
ผลต่างคือ 3, 5, 7 จึงเพิ่มต่ออีก 9|The differences are 3, 5, 7, so the next one is 9
เลขยกกำลังสิบและรูปมาตรฐาน|Powers of ten.
 คือหารด้วย ${10**k}| means divide by ${10**k}
แก้สมการ 1 และ 2 ขั้น|One-step and two-step equations.
ลบ ${b} ทั้งสองข้าง|Subtract ${b} from both sides
ลบ ${c}x ทั้งสองข้าง|Subtract ${c}x from both sides
ลบ ${b}: |Subtract ${b}: 
บวก ${b}: |Add ${b}: 
หาร ${a}: |Divide by ${a}: 
ลำดับการคิดคำนวณ|Brackets, powers, × ÷, then + −.
หารและคูณก่อน: |Divide and multiply first: 
คูณก่อน: |Multiply first: 
แล้วบวก: |Then add: 
วงเล็บก่อน: |Brackets first: 
แล้วคูณ: |Then multiply: 
ยกกำลังก่อน: |Powers first: 
\\nคูณ: |\\nMultiply: 
\\nลบ: |\\nSubtract: 
'mean, median, range'|'Mean, median and range.'
ผลรวมทั้งหมด = |Total of all numbers = 
ผลรวม ${n-1} ตัว = |Total of the ${n-1} known numbers = 
ตัวที่หาย = |Missing number = 
ผลรวมเดิม = |Old total = 
ผลรวมใหม่ = |New total = 
ผลรวม = |Total = 
เรียงก่อน: |Put them in order: 
ค่าตรงกลางคือ |The middle value is 
มากสุด − น้อยสุด = |Largest − smallest = 
ทศนิยมและเลขนัยสำคัญ|Decimal places and significant figures.
ดูทศนิยมตำแหน่งที่ ${d+1}: ถ้า 5 ขึ้นไปให้ปัดขึ้น\\nได้ |Look at decimal place ${d+1}. Round up if it is 5 or more.\\nAnswer: 
เก็บ ${s} หลักแรก แล้วดูหลักถัดไปว่าปัดขึ้นหรือไม่\\nได้ |Keep the first ${s} digit${s>1?'s':''}, then use the next digit to decide.\\nAnswer: 
แปลงค่าไปมา|Convert between all three.
จำนวนบวกและลบ|Positive and negative numbers.
บวกด้วยจำนวนลบเหมือนการลบ: |Adding a negative is the same as subtracting: 
ลบกับลบกลายเป็นบวก: |Subtracting a negative means adding: 
ลบคูณลบได้บวก: |Negative × negative = positive: 
ลบหารบวกได้ลบ: |Negative ÷ positive = negative: 
ส่วนลด กำไร เพิ่มและลด|Discounts, profit and change.
ส่วนลด = ${v} บาท|Discount = ${v} baht
เพิ่มขึ้น ${v} บาท|Increase = ${v} baht
กำไร = ${v} บาท|Profit = ${v} baht
เส้นรอบรูปและพื้นที่|Rectangles, triangles and more.
ฐาน × สูงตั้งฉาก|Base × perpendicular height
โจทย์หลายขั้น เน้นคิด|Multi-step thinking problems.
แต่ละคนเล่น ${n-1} เกม แต่ทุกเกมถูกนับสองครั้ง|Each player plays ${n-1} games, but every game is counted twice.
ตัวกลาง = |Middle number = 
ตัวมากสุด = |Largest = 
ไม่เท่าเดิม เพราะ 10% ครั้งหลังคิดจากจำนวนที่มากขึ้น|It is not the same as the start, because the second 10% is taken from a larger amount.
ต่างกัน ${k} ส่วน = ${k*4} ดังนั้น 1 ส่วน = 4|The difference is ${k} parts = ${k*4}, so 1 part = 4
รวม ${2*g+k} ส่วน|${2*g+k} parts altogether
รอบผสม 8 ข้อ|Mixed round
คละทุกหัวข้อของเทอม 1 และ 2|8 questions from Terms 1 and 2
'60 วินาที','คิดเร็วและแม่น สถิติดีสุด '+S.drill+' ข้อ'|'60-second drill','Fast and accurate. Best score: '+S.drill
page('60 วินาที'|page('60-second drill'
เลือกหัวข้อ|Choose a topic
${M[k][1]} ระดับ ${S.lv[k]||1}|${M[k][1]} Level ${S.lv[k]||1}
Maths รอบผสม|Maths mix
font-weight:700">0 ข้อ|font-weight:700">0 correct
'เฉลย '+|'Answer: '+
ok+' ข้อ'|ok+' correct'
'สถิติใหม่':'หมดเวลา'|'New record':'Time’s up'
เป้าหมายจากครู|Teacher targets
คำศัพท์ ไวยากรณ์ อดีต สะกดคำ และเลือกคำ|Vocabulary, grammar, past tense, spelling and word choice
ฝึกพูดอังกฤษ 2 นาที เตรียมสัมภาษณ์ทุน|Speak for 2 minutes. Good practice for interviews.
เลือกฝึกทีละอย่าง|Practise one skill
ความรู้สึกของคำ และเทคนิคโน้มน้าว|Connotations and persuasive techniques
เรื่องสั้นและคำถาม 4 ข้อ|A short text with 4 questions
สมุดคำศัพท์|Word book
">ฟัง<|">Listen<
English รอบผสม|English mix
พูดให้คุณพ่อหรือเพื่อนฟัง เป้าหมาย 2 ถึง 3 นาที แอปไม่ได้อัดเสียง|Speak to your dad or a friend for 2 to 3 minutes. The app does not record you.
เริ่มจับเวลา|Start the timer
เปลี่ยนหัวข้อ|Change topic
พูดจบแล้ว|I’ve finished
ให้คะแนนตัวเองตามจริง|Mark yourself honestly
ฉันบอกประเด็นหลักตั้งแต่ประโยคแรก|I gave my main point in the first sentence
ฉันยกตัวอย่างหรือตัวเลขจริง|I used a real example or number
ฉันอธิบายว่าทำไมเรื่องนี้สำคัญ|I explained why it matters
ฉันพูดชัดและมองคนฟัง|I spoke clearly and looked at my listener
จบรอบ|Finish round
คละทุกวิชา|8 questions from every subject
การ์ดของไนท์|My cards
ถึงเวลาทบทวน ${d} จาก ${S.cards.length} ใบ|${d} of ${S.cards.length} ready to review
จดสิ่งที่เรียนมา แล้วให้แอปถามกลับ|Write what you learned and let the app quiz you
เลือกวิชา|Choose a subject
ทบทวนรวมทุกวิชา|School mix
วันนี้เรียนอะไรมา เขียนเป็นคำถามของตัวเอง แอปจะถามกลับในอีก 1, 3, 7 และ 14 วัน|What did you learn today? Write your own question. The app will ask you again after 1, 3, 7 and 14 days.
>คำถาม<|>Question<
>คำตอบ<|>Answer<
เพิ่มการ์ด|Add card
>ทบทวน ${d} ใบ<|>Review ${d}<
">ลบ</button>|">Delete</button>
ลบจริงไหม|Really delete?
ทบทวนการ์ด|Review cards
เปิดคำตอบ|Show answer
ใบที่ ${i+1} จาก|Card ${i+1} of
>ยังจำไม่ได้<|>Not yet<
>จำได้<|>I knew it<
รุกจนใน 1|Mate in 1
รุกจนใน 2|Mate in 2
บังคับให้จนในสองตา|Force checkmate in two moves
หมากตัวเดียวโจมตีสองเป้า|One piece attacks two targets
ตรึงหมากไว้หน้าตัวที่สำคัญกว่า|Trap a piece in front of a more valuable one
ไล่ตัวใหญ่ให้หลบ แล้วกินตัวหลัง|Attack a big piece, then take what is behind it
เปิดทางให้หมากตัวหลังรุก|Move one piece so another gives check
โจทย์ผสม 5 ข้อ|Mixed puzzles
ไม่บอกว่าเป็นชั้นเชิงแบบไหน เหมือนเกมจริง|5 puzzles with no clue about the tactic, like a real game
เล่นเกมที่ค้างไว้ต่อ|Continue your game
เล่นกับคอมพิวเตอร์|Play the computer
ชนะ ${S.bot.w} แพ้ ${S.bot.l} เสมอ ${S.bot.d}|Won ${S.bot.w}, lost ${S.bot.l}, drawn ${S.bot.d}
ฝึกทีละแบบ|Practise one tactic
· แก้แล้ว ${done(t)} จาก ${c(t).length}|· ${done(t)} of ${c(t).length} solved
โจทย์ Chess|Chess puzzles
${w?'ขาว':'ดำ'}เดิน|${w?'White':'Black'} to move
'รุกจนในตาเดียว'|'Checkmate in one move'
'รุกจนในสองตา'|'Checkmate in two moves'
หาตาที่ดีที่สุด|Find the best move
ขอคำใบ้|Hint
ดูเฉลย<|Show solution<
ก่อนเดินทุกครั้ง ถามตัวเอง: มีตารุกไหม มีตากินไหม มีตาขู่ไหม|Before every move, ask: any checks? Any captures? Any threats?
'ถูกต้อง':'จำรูปแบบนี้ไว้'|'Correct':'Remember this pattern'
ยังไม่ใช่ ดูเฉลยได้ถ้าคิดเต็มที่แล้ว|Not that one. You can see the solution if you have tried your best.
ยังไม่ใช่ ลองดูว่าคู่ต่อสู้ตอบอย่างไรได้บ้าง|Not that one. How could your opponent reply?
ถูกแล้ว เดินต่อให้จบ|Right! Now finish it.
ลองเดินหมากตัวที่ขอบสีทอง|Try the piece with the gold border.
'สบายๆ','ปานกลาง','จริงจัง'|'Relaxed','Medium','Serious'
<h3>ระดับ</h3>|<h3>Level</h3>
<h3>เล่นสี</h3>|<h3>Play as</h3>
ขาว เดินก่อน|White, moves first
data-i="b">ดำ|data-i="b">Black
เริ่มเกม|Start game
ระดับ${LV[G.lv]} เล่นสี${G.sd==='w'?'ขาว':'ดำ'}|Level: ${LV[G.lv]}. You are ${G.sd==='w'?'White':'Black'}.
ถอยหนึ่งตา|Undo
'ยอมแพ้จริงไหม'|'Really resign?'
>ยอมแพ้<|>Resign<
ยังไม่มีการเดิน|No moves yet
เล่นใหม่|New game
เกมกับคอมพิวเตอร์|Game against computer
คอมพิวเตอร์รุกจน ลองดูตาที่พลาด|Checkmate. Which move went wrong?
รุกจน ไนท์ชนะ|Checkmate. You win!
'เสมอ'|'Draw'
'โดนรุก ตาของไนท์':'ตาของไนท์'|'Check! Your turn':'Your turn'
คอมพิวเตอร์กำลังคิด|The computer is thinking
จบเกมแล้ว ลองใหม่ได้เสมอ|Game over. Try again any time.
'อื่นๆ'|'Other'
['อาทิตย์','จันทร์','อังคาร','พุธ','พฤหัสบดี','ศุกร์','เสาร์']|['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
ยังไม่รู้วันส่ง ถามครู|No due date. Ask your teacher.
th-TH|en-GB
เลยมา ${-g} วัน (${d})|${-g} day${g===-1?'':'s'} late (${d})
ส่งวันนี้|Due today
ส่งพรุ่งนี้|Due tomorrow
อีก ${g} วัน (${d})|${g} days left (${d})
การบ้านค้างส่ง:|Homework to hand in:
การบ้านค้างส่ง|Homework to hand in
ต้องส่ง ${open.length} ชิ้น|${open.length} to hand in
ส่งครบแล้ว ไม่มีงานค้าง|All done. Nothing to hand in.
">แก้<|">Edit<
">ส่งแล้ว<|">Done<
>ส่งแล้ว</h3>|>Handed in</h3>
>ยังไม่ส่ง<|>Not done<
จดการบ้านใหม่|Add homework
วันนี้ตามตาราง Week ${w}|Today’s timetable (Week ${w})
>วิชา<|>Subject<
>ต้องทำอะไร<|>What do you need to do?<
เช่น worksheet หน้า 12|e.g. worksheet, page 12
>วันส่ง<|>Due date<
>บันทึก<|>Save<
ลบงานนี้|Delete
>ตารางการบ้าน<|>Homework timetable<
สัปดาห์นี้คือ|This week is
ถ้ามีหลายวิชา คั่นด้วยเครื่องหมายจุลภาค หลังปิดเทอมให้เลือก Week ใหม่|Use commas between subjects. Choose the week again after a holiday.
แก้การบ้าน|Edit homework
เตรียมสอบชิงทุน|Scholarship practice
ส่งผลให้คุณพ่อ|Share results with Dad
เครื่องนี้ยังไม่ได้เชื่อม คะแนนอยู่ในเครื่องนี้เท่านั้น|This device is not linked. Scores stay on this device only.
รหัสใช้ไม่ได้แล้ว ขอรหัสใหม่จากคุณพ่อ|This code no longer works. Ask Dad for a new one.
รอส่ง ${x.waiting} รอบ จะส่งเองเมื่อมีอินเทอร์เน็ต|Waiting to send: ${x.waiting}. It will send by itself when you are online.
เชื่อมแล้ว ผลฝึก ข้อที่พลาด และงานเขียนในข้อสอบส่งให้คุณพ่อครบแล้ว|Linked. Your results, missed questions and exam writing have all been sent to Dad.
หยุดส่งจากเครื่องนี้|Stop sending from this device
รหัสเชื่อมไม่ถูกต้อง|That link code is not right.
>รหัสเชื่อม<|>Link code<
>เชื่อม<|>Link<
รุกจนใน 2 แบบยาก|Mate in 2: hard
ตาแรกไม่ใช่ตาที่เห็นง่าย|The first move is not the obvious one
รุกจนใน 3|Mate in 3
คิดล่วงหน้าสามตา|Plan three moves ahead
วอร์มอัปก่อนเล่น|A quick warm-up
'รุกจนในสามตา'|'Checkmate in three moves'
สนามฝึกไวท์ไนท์|White Knight Practice
'กลับ'|'Back'
ฝึกเป้าหมายจากครู|Teacher targets
สรุปการฝึกของไนท์|Knight’s practice summary
`สัปดาห์นี้: ${w.length} รอบ ใน ${days} วัน (${w.length>=6?'ผ่านด่าน':'เป้า 6 รอบ'})`|`This week: ${w.length} rounds on ${days} days (${w.length>=6?'goal reached':'goal: 6 rounds'})`
.length} รอบ`)|.length} rounds`)
'ควรทบทวน: '|'To review: '
ข้อที่พลาดค้างอยู่: ${Object.keys(S.miss).length} ข้อ|Mistakes to fix: ${Object.keys(S.miss).length}
การบ้าน: ไม่มีงานค้าง|Homework: nothing to hand in
สรุปให้คุณพ่อ|Summary for Dad
${w.length} รอบ</p>|${w.length} round${w.length===1?'':'s'}</p>
สัปดาห์นี้ฝึก ${days} วัน ${w.length>=6?'ผ่านด่านแล้ว':'เป้าหมาย 6 รอบ'}|Practice days this week: ${days}. ${w.length>=6?'Goal reached!':'Goal: 6 rounds.'}
ควรทบทวนก่อน: |Review first: 
${x.x.n} ข้อ</small>|${x.x.n} done</small>
ยังไม่ได้ฝึก|Not practised yet
>ไม่มีงานค้าง<|>Nothing to hand in<
คัดลอกสรุป|Copy summary
เปอร์เซ็นต์นับเฉพาะการตอบถูกตั้งแต่ครั้งแรก |Percentages count first-try answers only. 
สำรองหรือย้ายไปเครื่องอื่น|Back up or move to another device
คัดลอกรหัสจากเครื่องเดิม แล้ววางในเครื่องใหม่ คะแนนและการบ้านจะตามไปทั้งหมด|Copy the code from the old device and paste it on the new one. Scores and homework all move across.
รหัสสำรอง|Backup code
คัดลอกรหัสของเครื่องนี้|Copy this device’s code
ใช้รหัสที่วาง|Use the pasted code
คัดลอกแล้ว|Copied
กดคัดลอกจากช่องด้านบน|Copy it from the box above
ย้ายข้อมูลเรียบร้อย|Data moved
แทนที่ข้อมูลในเครื่องนี้จริงไหม|Really replace the data on this device?
รหัสไม่ถูกต้อง ลองคัดลอกใหม่ให้ครบ|That code is not right. Copy all of it and try again.
'''
app=open(P+'app.js').read()
pairs=[l.split('|',1) if l.count('|')==1 else None for l in T.strip('\n').split('\n')]
bad=[l for l,p in zip(T.strip('\n').split('\n'),pairs) if p is None]
fix=[]
for l in bad:  # lines whose code holds || : split at the last single bar
    m=list(re.finditer(r'(?<!\|)\|(?!\|)',l)); i=m[0].start(); fix.append([l[:i],l[i+1:]])
pairs=[p for p in pairs if p]+fix
for a,b in sorted(pairs,key=lambda p:-len(p[0])):
    if a.startswith('\\\\n'): a=a.replace('\\\\n','\\n')
    a=a.replace('\\\\n','\\n'); b=b.replace('\\\\n','\\n')
    if a not in app: print('MISSING',a[:70])
    app=app.replace(a,b)
open(P+'app.en.js','w').write(app)
for n,l in enumerate(app.split('\n'),1):
    for m in re.finditer(r'.{0,25}[ก-๙][ก-๙ ]*.{0,25}',l): print(n,m.group()[:110])
