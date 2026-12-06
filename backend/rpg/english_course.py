"""Original bilingual beginner English notes and practice, independent of any syllabus."""
from copy import deepcopy

# Each topic supplies a rule, worked example, common mistake and two questions.
# Options and answer positions stay identical across interface languages.
TOPICS = [
    ("问候与告别", "Greetings", "hello 用于打招呼；goodbye 用于告别。", "Use hello to greet someone and goodbye to leave.", "Hello, Amy! — Hello, Ben!", "早上见面可以说 Good morning，不用说 Good night。", "Say Good morning when meeting in the morning; Good night is for parting at night.", [
        ("早上见到老师，选择合适的问候。", "Choose a greeting for meeting a teacher in the morning.", ["Good night.", "Good morning.", "Goodbye.", "See you tomorrow."], 1),
        ("你要离开了，选择合适的告别。", "You are leaving. Choose a farewell.", ["Hello!", "Welcome!", "Goodbye!", "Good morning!"], 2)]),
    ("常见物品", "Everyday objects", "book 是书，pen 是笔，chair 是椅子，bag 是包。", "A book is for reading, a pen for writing, a chair for sitting, and a bag for carrying things.", "I read a book. I write with a pen.", "根据物品的用途区分单词。", "Use an object's purpose to tell the words apart.", [
        ("哪一种物品通常用来写字？", "Which object do you usually write with?", ["a chair", "a bag", "a book", "a pen"], 3),
        ("哪一种物品通常可以坐？", "Which object do you usually sit on?", ["a chair", "a pen", "a book", "a bag"], 0)]),
    ("数字与数量", "Numbers", "one、two、three 分别表示一、二、三。", "One, two and three name quantities of 1, 2 and 3.", "Two books = 2 books. Three pens = 3 pens.", "数量大于一时，常见可数名词通常加 s。", "Common countable nouns usually add s for more than one.", [
        ("two books 表示几本书？", "How many books are two books?", ["1", "2", "3", "4"], 1),
        ("选择表示 3 的英文单词。", "Choose the English word for 3.", ["one", "two", "three", "four"], 2)]),
    ("颜色词", "Colours", "red 是红色，blue 是蓝色，green 是绿色。", "Red, blue and green are colour words.", "The red bag is on the green chair.", "颜色词通常放在名词之前：a red bag。", "A colour word usually comes before a noun: a red bag.", [
        ("red bag 中，哪个词表示颜色？", "In 'a red bag', which word names the colour?", ["red", "bag", "a", "none"], 0),
        ("选择自然的英文表达，表示一个蓝色的包。", "Choose the natural phrase for a bag that is blue.", ["a bag blue", "a blue", "blue a bag", "a blue bag"], 3)]),
    ("家庭与朋友", "Family and friends", "mother 是母亲，father 是父亲，friend 是朋友。", "Mother and father are family words. A friend is someone you know and like.", "This is my mother. Ben is my friend.", "my 表示‘我的’，放在名词前。", "My shows that something or someone belongs or relates to me; it goes before a noun.", [
        ("哪个英文单词表示母亲？", "Which word means a female parent?", ["friend", "mother", "book", "chair"], 1),
        ("选择表示‘我的朋友’的自然表达。", "Choose the natural phrase.", ["friend my", "I friend", "my friend", "me friend"], 2)]),
    ("礼貌请求", "Polite requests", "please 用于礼貌请求，thank you 用于表达感谢。", "Use please in a polite request and thank you to show gratitude.", "A pen, please. — Here you are. — Thank you!", "得到帮助后，说 Thank you，而不是只重复自己的请求。", "After receiving help, say Thank you instead of only repeating the request.", [
        ("别人帮你捡起书，你应该说什么？", "Someone picks up your book for you. What do you say?", ["Thank you!", "Good night!", "I am ten.", "A book, please."], 0),
        ("选择更礼貌的请求。", "Choose the more polite request.", ["Give pen!", "Pen now!", "You pen!", "A pen, please."], 3)]),
    ("I am 与 You are", "I am and you are", "I 与 am 搭配；you 与 are 搭配。", "Use am with I and are with you.", "I am a student. You are my friend.", "不要把 I am 写成 I is。", "Do not write I is; write I am.", [
        ("填空：I ___ a student.", "Complete: I ___ a student.", ["is", "am", "are", "be"], 1),
        ("填空：You ___ kind.", "Complete: You ___ kind.", ["am", "is", "are", "be"], 2)]),
    ("He is 与 She is", "He is and she is", "he、she、it 与 is 搭配。", "Use is with he, she and it.", "She is a teacher. He is a student.", "不要因为中文里省略‘是’，就在此类英文句子里漏掉 is。", "These English sentences need is before a noun or adjective.", [
        ("填空：She ___ happy.", "Complete: She ___ happy.", ["is", "am", "are", "be"], 0),
        ("选择正确的句子。", "Choose the correct sentence.", ["He am a student.", "He are a student.", "He a student.", "He is a student."], 3)]),
    ("a 与 an", "A and an", "a 或 an 表示一个。后面的词以元音音素开头时用 an。", "A and an mean one of something. Use an before a vowel sound.", "a book; an apple; an egg", "看发音，不只看字母；本关先练习 apple、egg 等常见词。", "Choose by sound, not only spelling. Start with familiar words like apple and egg.", [
        ("填空：___ apple", "Complete: ___ apple", ["a", "an", "two", "many"], 1),
        ("填空：___ book", "Complete: ___ book", ["an", "two", "a", "many"], 2)]),
    ("规则复数", "Regular plurals", "常见可数名词表示多个时，通常加 s。", "Many countable nouns add s when there is more than one.", "one book → two books; one pen → three pens", "本关只练规则复数，不把所有名词都当作直接加 s。", "This topic practises regular plurals; not every noun follows this pattern.", [
        ("填空：two ___", "Complete: two ___", ["books", "book", "a book", "an book"], 0),
        ("选择正确表达。", "Choose the correct phrase.", ["three pen", "a pens", "one pens", "three pens"], 3)]),
    ("一般现在时", "Present simple", "I、you、we、they 后用动词原形；he、she、it 后常加 s。", "Use the base verb after I, you, we and they. Often add s after he, she and it.", "I read every day. She reads every day.", "主语从 I 换成 she 时，注意 read 变为 reads。", "When I changes to she, read becomes reads.", [
        ("填空：She ___ every day.", "Complete: She ___ every day.", ["read", "reads", "reading", "to read"], 1),
        ("填空：I ___ English every day.", "Complete: I ___ English every day.", ["studies", "studying", "study", "to study"], 2)]),
    ("can 表示能力", "Can for ability", "can 表示‘能、会’，后面接动词原形。", "Can expresses ability. Use the base form of a verb after can.", "She can swim. I can read.", "can 后不要把 swim 改成 swims。", "Do not add s to swim after can.", [
        ("填空：She can ___.", "Complete: She can ___.", ["swim", "swims", "swimming", "to swim"], 0),
        ("选择正确句子。", "Choose the correct sentence.", ["He can reads.", "He can to read.", "He cans read.", "He can read."], 3)]),
    ("短文找姓名", "Find a name", "先读问题，再从短文里找直接出现的人名。", "Read the question first, then find the name stated in the text.", "My name is Amy. I am a student. → Name: Amy.", "不要把身份 student 当成人名。", "Student is a role, not a person's name.", [
        ("阅读：My name is Amy. I am a student. 她叫什么？", "Read: My name is Amy. I am a student. What is her name?", ["Ben", "Amy", "Student", "Teacher"], 1),
        ("阅读：This is Ben. He is my friend. 谁是我的朋友？", "Read: This is Ben. He is my friend. Who is my friend?", ["Amy", "Teacher", "Ben", "Book"], 2)]),
    ("短文找地点", "Find a place", "where 问地点。in the library 表示在图书馆。", "Where asks about a place. In the library tells us where someone is.", "Amy is in the library. → Where? In the library.", "区分 where（哪里）和 who（谁）。", "Distinguish where, asking about a place, from who, asking about a person.", [
        ("阅读：Ben is in the library. Ben 在哪里？", "Read: Ben is in the library. Where is Ben?", ["In the library", "Ben", "On Monday", "Two books"], 0),
        ("哪个词通常用于问地点？", "Which word usually asks about a place?", ["who", "when", "how many", "where"], 3)]),
    ("短文找时间", "Find a time", "when 问时间。at eight 表示在八点。", "When asks about time. At eight means at eight o'clock.", "Class starts at eight. → When? At eight.", "问题问时间时，不要只选句子里出现的人名。", "When the question asks about time, do not select a person's name.", [
        ("阅读：Class starts at eight. 什么时候开始上课？", "Read: Class starts at eight. When does class start?", ["In the library", "At eight", "Ben", "Two"], 1),
        ("阅读：We meet on Monday. 我们星期几见面？", "Read: We meet on Monday. Which day do we meet?", ["Friday", "Sunday", "Monday", "Saturday"], 2)]),
    ("短文找数量", "Find a quantity", "how many 用来问可数事物的数量。", "How many asks for the number of countable things.", "Amy has two books. → How many books? Two.", "数量和物品要对应；问书的数量，不要回答笔的数量。", "Match the number to the object asked about.", [
        ("阅读：Amy has two books and three pens. 她有几本书？", "Read: Amy has two books and three pens. How many books does she have?", ["Two", "Three", "One", "Four"], 0),
        ("阅读：Ben has four apples. Ben 有几个苹果？", "Read: Ben has four apples. How many apples does he have?", ["One", "Two", "Three", "Four"], 3)]),
    ("用语境理解词义", "Use context", "借助周围的简单句子，判断词语在这里的意思。", "Use the surrounding sentences to work out what a word means here.", "I am thirsty. I need water. → thirsty: needing a drink.", "不要只凭单词外形猜答案，要回到句子核对。", "Check the sentence instead of guessing from the appearance of a word.", [
        ("阅读：I am thirsty. I need water. thirsty 最可能是什么意思？", "Read: I am thirsty. I need water. What does thirsty most likely mean?", ["needing sleep", "needing a drink", "feeling cold", "feeling happy"], 1),
        ("阅读：I am hungry. I need food. hungry 最可能是什么意思？", "Read: I am hungry. I need food. What does hungry most likely mean?", ["needing water", "needing sleep", "needing food", "feeling cold"], 2)]),
    ("抓住短文主要内容", "Find the main idea", "主要内容概括整段文字，不是只重复一个小细节。", "The main idea describes the whole text, not only one small detail.", "I have a cat. It is small. It likes milk. → This text is about my cat.", "选项需要得到短文支持，不能凭空添加新事件。", "The answer must be supported by the text; do not add an event that is not stated.", [
        ("阅读：I have a cat. It is small. It likes milk. 短文主要写什么？", "Read: I have a cat. It is small. It likes milk. What is the text mainly about?", ["My cat", "My school", "My teacher", "My holiday"], 0),
        ("阅读：Ben is my friend. We read and play together. 选择最合适的标题。", "Read: Ben is my friend. We read and play together. Choose the best title.", ["A Red Bag", "My Lunch", "The Weather", "My Friend Ben"], 3)]),
]

POSITIONS = [[-0.82, -0.44], [-0.82, 0.44], [-0.22, -0.58], [-0.14, 0.38], [0.36, -0.18], [0.84, 0.04]]


def get_chapters(lang="zh"):
    en = lang == "en"
    names = [("日常词汇", "Everyday words"), ("基础句型", "Simple sentences"), ("短文理解", "Short reading")]
    chapters = []
    for ci, names_pair in enumerate(names):
        cid = f"ch-{ci+1}"
        chapter = {"id": cid, "index": ci+1, "code": f"SECTOR {ci+1:02d}",
                   "name": names_pair[en], "subtitle": ("从简单例句开始，一次练一个知识点。", "One topic at a time, starting with simple examples.")[en],
                   "discipline": ("基础英语", "Beginner English")[en], "boss_id": ["cipher", "arbiter_boss", "architect"][ci],
                   "boss_hp": 10+ci*2, "pos3d": [[-5, .3, -2], [0, .6, 2], [5, .3, -2]][ci],
                   "prereq_chapters": [] if ci == 0 else [f"ch-{ci}"], "nodes": []}
        for ni, row in enumerate(TOPICS[ci*6:(ci+1)*6]):
            nid = f"en{ci+1}-n{ni+1}"
            topic = row[en]
            qs = []
            for qi, (zh, eng, options, answer) in enumerate(row[7]):
                explanation = row[3] if en else row[2]
                qs.append({"id": f"{nid}-q{qi+1}", "difficulty": "easy", "prompt": eng if en else zh,
                           "options": list(options), "correct": answer,
                           "hint": row[4], "explanation": explanation + (f" Correct answer: {options[answer]}" if en else f" 正确答案：{options[answer]}")})
            # Two open beacons, then practise/resources, then the chapter guardian.
            prerequisites = [[], [], [f"en{ci+1}-n1"], [f"en{ci+1}-n2"], [f"en{ci+1}-n3", f"en{ci+1}-n4"], [f"en{ci+1}-n5"]][ni]
            chapter['nodes'].append({"id": nid, "code": f"E{ci+1}-{ni+1:02d}", "chapter_id": cid,
                "name": topic, "topic": topic, "archetype": ("文本与阐释型", "Text & Interpretation")[en],
                "role": ["beacon", "beacon", "mine", "drill", "drill", "fortress"][ni], "prereq": prerequisites,
                "pos2d": POSITIONS[ni], "questions": qs,
                "manual": {"intuition": ("先看例句，再尝试用自己的话解释规则。", "Read the example, then explain the rule in plain language.")[en],
                           "core": row[3] if en else row[2], "example": row[4], "pitfall": row[6] if en else row[5],
                           "source": ("智域矩阵团队自编英语练习；虚构人物与场景。", "Original Noesis Matrix English practice; fictional people and scenarios.")[en]}})
        chapters.append(chapter)
    return deepcopy(chapters)


def trial_questions(lang="zh"):
    questions = get_chapters(lang)[0]['nodes'][0]['questions']
    for idx, q in enumerate(questions): q['id'] = f"english-trial-{idx+1}"
    return questions
