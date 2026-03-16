import csv
import json
import io

data = '''Từ vựng,Ý nghĩa tiếng Việt,Giải thích bằng tiếng Anh (A1-A2)
Abandon (v.),"Rời bỏ, bỏ rơi",To leave someone or something and not come back.
Ability (n.),Khả năng,The fact that you can do something.
Able (adj.),"Có thể, có khả năng",You have the power or skill to do something.
"Above (prep., adv.)","Ở trên, phía trên",Higher than something else.
Abroad (adv.),Nước ngoài,In or to a different country.
Absolute (adj.),"Tuyệt đối, hoàn toàn",Very great or to the largest degree possible.
Absolutely (adv.),"Chắc chắn, hoàn toàn","Completely. Used to say ""yes"" strongly."
Academic (adj.),Thuộc về học thuật,"Related to schools, colleges, and studying."
Acceptable (adj.),Có thể chấp nhận,"Good enough; people say ""OK"" to it."
"Access (n., v.)","Truy cập, lối vào",A way to get into a place or see information.
Accident (n.),Tai nạn,Something bad that happens by chance.
Accompany (v.),"Đi cùng, đồng hành",To go with someone to a place.
According to (prep.),Theo như,As stated by someone or something.
"Account (n., v.)","Tài khoản; báo cáo","A record of money in a bank; or a story."
Accurate (adj.),Chính xác,"Correct, exact, and without mistakes."
Accuse (v.),Buộc tội,To say that someone did something bad.
Achieve (v.),Đạt được,To finish something well after hard work.
Achievement (n.),Thành tựu,A very good thing that you did.
Acknowledge (v.),Công nhận,To accept that something is true.
Acquire (v.),"Có được, thu mua",To get something (usually by buying it).
"Across (prep., adv.)",Băng qua,From one side to the other side.
"Act (v., n.)","Hành động, diễn",To do something or perform in a movie.
Active (adj.),Năng động,"Doing a lot of things; moving a lot."
Actress (n.),Nữ diễn viên,A woman who acts in a play or movie.
Actual (adj.),"Thực sự, thực tế","Real; not guessed or planned."
Actually (adv.),Thực ra,Used to say what is really true.
Addition (n.),Sự thêm vào,Adding one thing to another thing.
Additional (adj.),"Thêm, bổ sung","Extra; more than what is already there."
"Address (n., v.)","Địa chỉ; giải quyết","Where you live; or to deal with a problem."
Administration (n.),Sự quản lý,Managing a business or organization.
Admire (v.),Ngưỡng mộ,To like and respect someone very much.
Admit (v.),Thừa nhận,To say that you did something (often bad).
"Advance (n., v., adj.)","Tiến bộ, nâng cao",To move forward or develop.
Advanced (adj.),Trình độ cao,At a high level of learning.
Advantage (n.),Lợi thế,A thing that helps you to be better.
Adventure (n.),Cuộc phiêu lưu,An exciting and sometimes dangerous trip.
Advertise (v.),Quảng cáo,To tell people about a product to sell it.
Advertisement (n.),Mẩu quảng cáo,A picture or short film that sells something.
Advertising (n.),Ngành quảng cáo,The business of making advertisements.
Advice (n.),Lời khuyên,Ideas you give to help someone.
Advise (v.),Khuyên bảo,To tell someone what they should do.
Affair (n.),"Sự việc, công chuyện",An event or a situation.
Affect (v.),Ảnh hưởng,To cause a change in someone or something.
Afford (v.),Có đủ khả năng chi trả,To have enough money to buy something.
Afraid (adj.),Sợ hãi,"Feeling fear; scared."
"After (prep., conj.)",Sau khi,"Later than something; next in time."
Afterward (adv.),Sau đó,At a later time.
Against (prep.),"Chống lại, phản đối","Next to; or disagreeing with someone."
Agency (n.),"Đại lý, cơ quan",A business that provides a service.
Agenda (n.),Chương trình nghị sự,A list of things to do or talk about in a meeting.
Agent (n.),"Đại lý, người đại diện",A person who does business for another person.
Aggressive (adj.),"Hung hăng, quyết liệt","Being angry or ready to fight; or working very hard to win."
Agreement (n.),"Sự đồng ý, hợp đồng","When two people say ""yes"" to the same idea or plan."
Ah (exclam.),"À, ồ (thán từ)",A sound you make when you understand or feel something.
Ahead (adv.),Phía trước,In front of you or in the future.
"Aid (n., v.)","Sự giúp đỡ, viện trợ","Money, food, or help for people who need it."
"Aim (v., n.)","Mục tiêu, nhắm vào",A goal; something you want to do.
Aircraft (n.),"Máy bay, phi cơ","A vehicle that flies, like a plane or helicopter."
Airline (n.),Hãng hàng không,A company that takes people to places by plane.
Airport (n.),Sân bay,A place where planes take off and land.
"Alarm (n., v.)","Báo thức, cảnh báo",A loud sound that wakes you up or tells you about danger.
Alcoholic (adj.),Có cồn,A drink that contains alcohol (like beer or wine).
Alive (adj.),Còn sống,Living; not dead.
"All (det., pron., adv.)",Tất cả,Every person or every thing in a group.
"All right (adj., adv.)","Ổn, được",Good enough; okay.
Almost (adv.),Gần như,"Not 100%, but very close (like 90% or 99%)."
"Alone (adj., adv.)",Một mình,Without any other people.
"Along (prep., adv.)",Dọc theo,Moving from one end of a road or river to the other.
Already (adv.),"Rồi, đã xong",Used to say that something happened before now.
Also (adv.),"Cũng, ngoài ra","""And"" or ""too""."
Alter (v.),Thay đổi,To change something a little bit.
"Alternative (n., adj.)","Thay thế, khác",Another choice that you can use or do.
Although (conj.),Mặc dù,"Used to show two different ideas (like ""but"")."
Amazed (adj.),Kinh ngạc,Very surprised.
Amazing (adj.),Tuyệt vời,Very good or very surprising.
Ambition (n.),Tham vọng,A strong wish to be successful or famous.
Among (prep.),"Giữa, trong số",In the middle of a group of things or people.
"Amount (n., v.)",Số lượng,How much of something there is.
Analysis (n.),Sự phân tích,Looking at something carefully to understand it.
Analyze (v.),Phân tích,To study something in detail.
Ancient (adj.),Cổ xưa,"Very, very old."
And (conj.),Và,Used to join two words or sentences.
Anger (n.),Sự tức giận,A strong feeling when you are not happy about something.
Angle (n.),Góc,The space between two lines that meet.
Angry (adj.),Tức giận,Feeling mad or upset.
Ankle (n.),Cổ chân,The part of your body between your leg and your foot.
Anniversary (n.),Lễ kỷ niệm,A day every year to remember a special event.
Announce (v.),Thông báo,To tell people something officially.
Announcement (n.),Lời thông báo,Something someone says to give information.
Annoy (v.),Làm phiền,To make someone a little bit angry.
Annoyed (adj.),Thấy phiền,Feeling a little bit angry.
Annoying (adj.),Gây khó chịu,Something that makes you feel a bit angry.
Annual (adj.),Hàng năm,Happening once every year.
"Another (det., pron.)",Một cái khác,One more thing; a different one.
"Answer (n., v.)",Trả lời,What you say when someone asks you a question.
Anxious (adj.),Lo lắng,Feeling worried or nervous.
"Any (det., pron., adv.)",Bất cứ,It doesn't matter which one.
Anybody (pron.),Bất kỳ ai,Any person.
Anymore (adv.),Nữa (câu phủ định),Not now (used when something has stopped).
Anyone (pron.),Bất kỳ ai,"The same as ""anybody""."
Anything (pron.),Bất cứ thứ gì,Any thing.
Anyway (adv.),Dù sao đi nữa,Used to change the topic or finish talking.
"Anywhere (adv., pron.)",Bất cứ đâu,Any place.
Apart (adv.),Tách rời,Not together; with a space in between.
Apartment (n.),Căn hộ,"A set of rooms to live in, usually in a big building."
Apologize (v.),Xin lỗi,"To say ""I am sorry"" for doing something wrong."
App (n.),Ứng dụng,A software program on your phone or computer.
Apparent (adj.),Rõ ràng,Easy to see or understand.
Apparently (adv.),"Hình như, rõ ràng là",Used to say what seems to be true.
"Appeal (n., v.)","Thu hút; kêu gọi",To be attractive; or to ask for help seriously.
Appear (v.),Xuất hiện,To start to be seen or be present.
Appearance (n.),"Ngoại hình; sự xuất hiện",The way someone or something looks.
Application (n.),"Đơn xin; ứng dụng",A formal request (for a job); or a program.
Appointment (n.),Cuộc hẹn,A plan to meet someone at a specific time.
Appreciate (v.),"Trân trọng, cảm kích","To say ""thank you"" or value something/someone."
"Approach (n., v.)",Tiếp cận,To come closer to something or someone.
Appropriate (adj.),Phù hợp,Right or suitable for a situation.
Approval (n.),Sự chấp thuận,"When someone says ""yes"" to your plan."
Approve (v.),Tán thành,To think that something is good or right.
Approximately (adv.),Khoảng chừng,"Close to a number, but not exactly."
April (n.),Tháng Tư,The fourth month of the year.
Architect (n.),Kiến trúc sư,A person who designs buildings.
Architecture (n.),Kiến trúc,The design and style of buildings.
Argue (v.),Tranh cãi,To speak angrily because you disagree.
Argument (n.),Sự tranh cãi,An angry talk between people who disagree.
Arise (v.),Phát sinh,To happen or start to exist (often for problems).
Arm (n.),Cánh tay,The part of the body from the shoulder to the hand.
Armed (adj.),Có vũ trang,Carrying weapons (like guns).
Arms (n.),Vũ khí,"Weapons, especially guns."
"Around (prep., adv.)",Xung quanh,In a circle; or near a place.
Arrange (v.),Sắp xếp,To plan or put things in a neat order.
Arrangement (n.),Sự sắp xếp,A plan or the way things are placed.
"Arrest (v., n.)",Bắt giữ,When the police take someone to the station.
Arrival (n.),Sự đến nơi,The act of coming to a place.
Arrive (v.),Đến nơi,To reach a place at the end of a trip.
Article (n.),"Bài báo; đồ vật",A story in a newspaper; or a thing.
Artificial (adj.),Nhân tạo,Not natural; made by people.
Artist (n.),"Họa sĩ, nghệ sĩ","A person who paints, draws, or makes art."
Artistic (adj.),Có tính nghệ thuật,Good at art or related to art.
"As (prep., adv., conj.)","Như là; khi; bởi vì",Used to compare or show time/reason.
Ashamed (adj.),Xấu hổ,Feeling bad because you did something wrong.
Aside (adv.),Sang một bên,To one side; out of the way.
Ask (v.),Hỏi,To say a question to get information.
Asleep (adj.),Đang ngủ,In a state of sleep.
Aspect (n.),Khía cạnh,One part of a situation or problem.
Assess (v.),Đánh giá,To judge the quality or size of something.
Assessment (n.),Sự đánh giá,A test or an opinion about something.
Assignment (n.),"Bài tập, nhiệm vụ",Work that you must do (at school or job).
Assist (v.),Giúp đỡ,To help someone.
"Assistant (n., adj.)",Trợ lý,A person who helps a boss or a professional.
Associate (v.),"Liên kết, kết giao",To connect one thing with another in your mind.
Associated (adj.),Liên quan,Connected to something.
Association (n.),Hiệp hội,A group of people with the same interest.
Assume (v.),Giả định,To think something is true without proof.
At (prep.),Tại,Used to show a place or a time.
Athlete (n.),Vận động viên,A person who is very good at sports.
Atmosphere (n.),Bầu không khí,The air around us; or the feeling of a place.
Attach (v.),Đính kèm,To join one thing to another.
"Attempt (n., v.)",Cố gắng,To try to do something (often difficult).
Attend (v.),Tham dự,"To go to an event, a meeting, or a school."
Attention (n.),Sự chú ý,Looking or listening carefully.
Attorney (n.),Luật sư,A professional lawyer who helps people in court.
Attract (v.),Thu hút,To make someone or something come closer or be interested.
Attraction (n.),"Sự thu hút; điểm du lịch",Something people want to see (like a museum or park).
Attractive (adj.),"Hấp dẫn, đẹp",Very nice to look at; beautiful or handsome.
Aunt (n.),"Cô, dì, bác gái",The sister of your mother or father.
Author (n.),Tác giả,A person who writes books or stories.
Authority (n.),"Thẩm quyền, chính quyền",The power to give orders and make decisions.
Automatic (adj.),Tự động,Working by itself without a person's help.
Automatically (adv.),Một cách tự động,When something happens by itself.
Available (adj.),Có sẵn,You can buy it or use it; not busy.
"Average (adj., n., v.)",Trung bình,Normal; in the middle (not too high or low).
"Award (n., v.)",Giải thưởng,A prize you get for doing something very well.
Aware (adj.),"Nhận thức, biết",Knowing that something is happening or exists.
Away (adv.),"Xa, đi khỏi",To or at a distance from a place.
Awesome (adj.),Tuyệt vời,"Very good, great, or impressive."
Awful (adj.),Kinh khủng,Very bad or very unpleasant.'''

f = io.StringIO(data)
reader = csv.reader(f)
next(reader)
result = []
for row in reader:
    if len(row) >= 3:
        word = row[0].strip()
        vie_meaning = row[1].strip()
        eng_meaning = row[2].strip()
        phrase = "<strong>" + word + "</strong> - " + vie_meaning
        result.append({'word': word, 'meaning': eng_meaning, 'phrase': phrase, 'category': 'a'})

with open("d:\\web\\3000 word\\data.json", "w", encoding="utf-8") as out:
    out.write(json.dumps(result, ensure_ascii=False, indent=4))
