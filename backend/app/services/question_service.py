import random
from ..extensions import db
from ..models import Question

# ---------------------------------------------------------------------------
# Question bank, grouped by topic.
# Each entry: (question text, [4 options], index of correct option 0-3, difficulty)
# ---------------------------------------------------------------------------
QUESTION_BANK = {
    "Farming": [
        ("Which crop is grown in flooded fields called paddies?", ["Wheat", "Rice", "Maize", "Barley"], 1, "easy"),
        ("Which animal gives us the most milk in Indian villages?", ["Goat", "Horse", "Buffalo", "Camel"], 2, "easy"),
        ("Which tool is traditionally used to plough a field?", ["Hammer", "Plough", "Saw", "Spade only"], 1, "easy"),
        ("Which crop is often called white gold?", ["Rice", "Cotton", "Sugarcane", "Jute"], 1, "easy"),
        ("Which crop do we get sugar from?", ["Wheat", "Sugarcane", "Cotton", "Tea"], 1, "easy"),
        ("Which animal gives us wool?", ["Cow", "Sheep", "Dog", "Pig"], 1, "easy"),
        ("Kharif crops are sown at the start of which season?", ["Winter", "Monsoon", "Spring", "Autumn"], 1, "medium"),
        ("Which of these is a Rabi crop?", ["Rice", "Cotton", "Wheat", "Maize"], 2, "medium"),
        ("Which revolution increased food grain production in India?", ["White", "Green", "Blue", "Yellow"], 1, "easy"),
        ("The White Revolution in India is related to which product?", ["Wheat", "Milk", "Fish", "Eggs"], 1, "medium"),
        ("Roots of legume plants help add which nutrient to the soil?", ["Potassium", "Nitrogen", "Calcium", "Iron"], 1, "hard"),
        ("Which crop is known as the golden fibre?", ["Cotton", "Jute", "Hemp", "Silk"], 1, "medium"),
    ],
    "Science": [
        ("What is the gas that plants take in from the air?", ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"], 2, "easy"),
        ("Which planet is known as the Red Planet?", ["Venus", "Mars", "Jupiter", "Saturn"], 1, "easy"),
        ("Which part of a plant absorbs water from the soil?", ["Leaf", "Flower", "Stem", "Root"], 3, "easy"),
        ("Which is the largest mammal on Earth?", ["Elephant", "Blue whale", "Giraffe", "Hippopotamus"], 1, "easy"),
        ("What is the chemical formula of water?", ["CO2", "H2O", "O2", "NaCl"], 1, "easy"),
        ("Which is the largest planet in our solar system?", ["Earth", "Jupiter", "Saturn", "Neptune"], 1, "easy"),
        ("Which vitamin do we get from sunlight?", ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"], 3, "easy"),
        ("Which is the hardest natural substance?", ["Iron", "Gold", "Diamond", "Quartz"], 2, "easy"),
        ("Which planet is closest to the Sun?", ["Venus", "Mercury", "Earth", "Mars"], 1, "easy"),
        ("Which organ pumps blood in the body?", ["Lungs", "Liver", "Heart", "Kidney"], 2, "easy"),
        ("Which gas makes up most of Earth's atmosphere?", ["Oxygen", "Nitrogen", "Carbon dioxide", "Argon"], 1, "medium"),
        ("What is called the powerhouse of the cell?", ["Nucleus", "Mitochondria", "Ribosome", "Membrane"], 1, "medium"),
        ("Which blood group is the universal donor?", ["A positive", "B positive", "AB positive", "O negative"], 3, "medium"),
        ("Which metal is liquid at room temperature?", ["Iron", "Mercury", "Copper", "Zinc"], 1, "medium"),
        ("How many bones are there in an adult human body?", ["186", "206", "226", "246"], 1, "medium"),
        ("Which part of the eye controls the size of the pupil?", ["Cornea", "Iris", "Retina", "Lens"], 1, "hard"),
        ("Plants make their own food by which process?", ["Respiration", "Photosynthesis", "Digestion", "Evaporation"], 1, "easy"),
        ("Who invented the telephone?", ["Thomas Edison", "Alexander Graham Bell", "Nikola Tesla", "Marconi"], 1, "medium"),
    ],
    "Geography": [
        ("Which river is called the Ganga of the South?", ["Godavari", "Krishna", "Kaveri", "Tungabhadra"], 0, "medium"),
        ("What is the capital city of India?", ["Mumbai", "Kolkata", "New Delhi", "Chennai"], 2, "easy"),
        ("Which season brings the monsoon rains to India?", ["Winter", "Summer", "Rainy season", "Spring"], 2, "easy"),
        ("Which city is known as the Pearl City of India?", ["Hyderabad", "Chennai", "Pune", "Mysuru"], 0, "medium"),
        ("Which is the largest Indian state by area?", ["Madhya Pradesh", "Rajasthan", "Maharashtra", "Uttar Pradesh"], 1, "medium"),
        ("In which city is the Taj Mahal?", ["Delhi", "Jaipur", "Agra", "Lucknow"], 2, "easy"),
        ("How many states are there in India?", ["26", "27", "28", "29"], 2, "medium"),
        ("How many continents are there on Earth?", ["5", "6", "7", "8"], 2, "easy"),
        ("Which is the largest ocean?", ["Atlantic", "Indian", "Pacific", "Arctic"], 2, "easy"),
        ("Which river flows through Rajahmundry?", ["Krishna", "Godavari", "Penna", "Kaveri"], 1, "medium"),
        ("Which is the highest mountain peak in India?", ["Mount Everest", "K2", "Kangchenjunga", "Nanda Devi"], 2, "hard"),
        ("Which desert is found in Rajasthan?", ["Gobi", "Sahara", "Thar", "Kalahari"], 2, "easy"),
        ("Which is the smallest state of India by area?", ["Goa", "Sikkim", "Tripura", "Kerala"], 0, "medium"),
        ("Which Indian state has the longest coastline?", ["Tamil Nadu", "Gujarat", "Kerala", "Odisha"], 1, "hard"),
        ("Which is the largest hot desert in the world?", ["Thar", "Arabian", "Sahara", "Kalahari"], 2, "medium"),
        ("Which river is known as the Sorrow of Bihar?", ["Ganga", "Kosi", "Son", "Gandak"], 1, "hard"),
        ("Which Indian city is called the Silicon Valley of India?", ["Hyderabad", "Pune", "Chennai", "Bengaluru"], 3, "easy"),
        ("Which is the largest country in the world by area?", ["China", "Canada", "Russia", "USA"], 2, "easy"),
        ("Which sea lies to the west of India?", ["Bay of Bengal", "Arabian Sea", "Red Sea", "Black Sea"], 1, "easy"),
        ("Which city is known as the City of Joy?", ["Mumbai", "Kolkata", "Delhi", "Patna"], 1, "medium"),
    ],
    "History": [
        ("Who is known as the Father of the Nation in India?", ["Jawaharlal Nehru", "Mahatma Gandhi", "Subhas Chandra Bose", "Sardar Patel"], 1, "easy"),
        ("Who wrote the Indian national anthem?", ["Bankim Chandra", "Rabindranath Tagore", "Sarojini Naidu", "Premchand"], 1, "medium"),
        ("On which date is Independence Day celebrated in India?", ["26 January", "15 August", "2 October", "14 November"], 1, "easy"),
        ("On which date is Republic Day celebrated in India?", ["26 January", "15 August", "2 October", "1 May"], 0, "easy"),
        ("On which date was Mahatma Gandhi born?", ["2 October", "15 August", "26 January", "14 November"], 0, "easy"),
        ("Who was the first Prime Minister of India?", ["Jawaharlal Nehru", "Sardar Patel", "Mahatma Gandhi", "Lal Bahadur Shastri"], 0, "easy"),
        ("In which year did India become independent?", ["1945", "1947", "1950", "1952"], 1, "easy"),
        ("Who was the first President of India?", ["Rajendra Prasad", "S. Radhakrishnan", "Zakir Husain", "V. V. Giri"], 0, "medium"),
        ("Who is known as the Iron Man of India?", ["Bhagat Singh", "Sardar Vallabhbhai Patel", "Lala Lajpat Rai", "Tilak"], 1, "medium"),
        ("Who built the Taj Mahal?", ["Akbar", "Shah Jahan", "Babur", "Aurangzeb"], 1, "easy"),
        ("Who chaired the drafting committee of the Indian Constitution?", ["B. R. Ambedkar", "Nehru", "Rajendra Prasad", "Patel"], 0, "medium"),
        ("In which year did the Quit India Movement begin?", ["1930", "1942", "1946", "1919"], 1, "hard"),
        ("Who gave the slogan Jai Jawan Jai Kisan?", ["Nehru", "Gandhi", "Lal Bahadur Shastri", "Indira Gandhi"], 2, "medium"),
        ("Who was the first woman Prime Minister of India?", ["Sarojini Naidu", "Indira Gandhi", "Pratibha Patil", "Sonia Gandhi"], 1, "easy"),
        ("Who is called the Missile Man of India?", ["Vikram Sarabhai", "A. P. J. Abdul Kalam", "Homi Bhabha", "C. V. Raman"], 1, "easy"),
        ("In which year was the Battle of Plassey fought?", ["1757", "1857", "1664", "1526"], 0, "hard"),
        ("Who founded the Maurya Empire?", ["Ashoka", "Chandragupta Maurya", "Bindusara", "Harsha"], 1, "hard"),
    ],
    "Culture": [
        ("Which festival is called the festival of harvest in Andhra Pradesh?", ["Diwali", "Sankranti", "Holi", "Onam"], 1, "easy"),
        ("Which festival marks the Telugu New Year?", ["Pongal", "Ugadi", "Onam", "Baisakhi"], 1, "easy"),
        ("Which instrument has black and white keys?", ["Guitar", "Piano", "Flute", "Drum"], 1, "easy"),
        ("Which classical dance form comes from Andhra Pradesh?", ["Kathak", "Kuchipudi", "Odissi", "Manipuri"], 1, "medium"),
        ("Which festival is known as the festival of lights?", ["Holi", "Diwali", "Eid", "Baisakhi"], 1, "easy"),
        ("Which festival is celebrated by playing with colours?", ["Diwali", "Holi", "Onam", "Dussehra"], 1, "easy"),
        ("Bharatanatyam is a classical dance from which state?", ["Kerala", "Tamil Nadu", "Karnataka", "Odisha"], 1, "medium"),
        ("Onam is the harvest festival of which state?", ["Kerala", "Punjab", "Assam", "Gujarat"], 0, "easy"),
        ("Pandit Ravi Shankar was famous for playing which instrument?", ["Sarod", "Sitar", "Tabla", "Veena"], 1, "medium"),
        ("Bathukamma, a festival of flowers, is celebrated in which state?", ["Telangana", "Kerala", "Goa", "Bihar"], 0, "medium"),
        ("Eid-ul-Fitr is celebrated at the end of which month?", ["Muharram", "Ramadan", "Rajab", "Safar"], 1, "medium"),
        ("Which language is the official language of Andhra Pradesh?", ["Tamil", "Kannada", "Telugu", "Hindi"], 2, "easy"),
    ],
    "Maths": [
        ("What is 12 multiplied by 12?", ["124", "132", "144", "154"], 2, "easy"),
        ("Which is the smallest prime number?", ["0", "1", "2", "3"], 2, "medium"),
        ("What is the square root of 81?", ["7", "8", "9", "10"], 2, "easy"),
        ("What is 25 multiplied by 4?", ["90", "100", "110", "120"], 1, "easy"),
        ("How many sides does a hexagon have?", ["5", "6", "7", "8"], 1, "easy"),
        ("What is 15 percent of 200?", ["20", "25", "30", "35"], 2, "medium"),
        ("What is the value of pi up to two decimal places?", ["3.12", "3.14", "3.16", "3.18"], 1, "easy"),
        ("What is the sum of all angles in a triangle?", ["90 degrees", "180 degrees", "270 degrees", "360 degrees"], 1, "easy"),
        ("What is 7 cubed (7 x 7 x 7)?", ["49", "243", "343", "441"], 2, "hard"),
        ("What comes next in the series 2, 4, 8, 16?", ["24", "30", "32", "36"], 2, "easy"),
        ("What is the LCM of 4 and 6?", ["8", "10", "12", "24"], 2, "medium"),
        ("What is 1000 divided by 8?", ["100", "115", "125", "150"], 2, "medium"),
    ],
    "Nature": [
        ("What do bees make?", ["Silk", "Honey", "Wax paper", "Jam"], 1, "easy"),
        ("How many colours are there in a rainbow?", ["5", "6", "7", "8"], 2, "easy"),
        ("Which animal is called the ship of the desert?", ["Horse", "Camel", "Donkey", "Ox"], 1, "easy"),
        ("Which is the fastest land animal?", ["Lion", "Cheetah", "Horse", "Deer"], 1, "medium"),
        ("Which is the tallest animal in the world?", ["Elephant", "Giraffe", "Camel", "Horse"], 1, "easy"),
        ("Which of these birds cannot fly?", ["Parrot", "Ostrich", "Eagle", "Crow"], 1, "easy"),
        ("Which animal is called the king of the jungle?", ["Tiger", "Lion", "Elephant", "Bear"], 1, "easy"),
        ("How many legs does a spider have?", ["6", "8", "10", "12"], 1, "easy"),
        ("Which is the only mammal that can truly fly?", ["Bat", "Flying squirrel", "Peacock", "Owl"], 0, "medium"),
        ("Which tree is the national tree of India?", ["Neem", "Banyan", "Peepal", "Mango"], 1, "medium"),
        ("What is a baby kangaroo called?", ["Cub", "Joey", "Calf", "Pup"], 1, "medium"),
        ("Which is the national aquatic animal of India?", ["Whale shark", "Ganges river dolphin", "Sea turtle", "Rohu fish"], 1, "hard"),
        ("Which insect makes silk?", ["Bee", "Silkworm", "Ant", "Spider"], 1, "easy"),
    ],
    "General": [
        ("How many days are there in a leap year?", ["364", "365", "366", "367"], 2, "easy"),
        ("Which is the national animal of India?", ["Lion", "Tiger", "Elephant", "Leopard"], 1, "easy"),
        ("Which is the national bird of India?", ["Peacock", "Parrot", "Sparrow", "Crow"], 0, "easy"),
        ("Which is the national flower of India?", ["Rose", "Lotus", "Marigold", "Jasmine"], 1, "easy"),
        ("How many hours are there in one day?", ["12", "24", "36", "48"], 1, "easy"),
        ("Which colour is at the top of the Indian flag?", ["Green", "White", "Saffron", "Blue"], 2, "easy"),
        ("How many spokes are there in the Ashoka Chakra?", ["12", "18", "24", "32"], 2, "hard"),
        ("What is the currency of India?", ["Dollar", "Rupee", "Taka", "Yen"], 1, "easy"),
        ("Which is the national fruit of India?", ["Banana", "Mango", "Apple", "Orange"], 1, "medium"),
        ("On which date is Teachers' Day celebrated in India?", ["5 September", "14 November", "2 October", "1 May"], 0, "medium"),
        ("On which date is Children's Day celebrated in India?", ["5 September", "14 November", "26 January", "15 August"], 1, "easy"),
    ],
    "Technology": [
        ("What does CPU stand for?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Control Power Unit"], 0, "medium"),
        ("What does WWW stand for?", ["World Wide Web", "Wide World Web", "Web World Wide", "World Web Window"], 0, "easy"),
        ("Which of these is an input device?", ["Monitor", "Printer", "Speaker", "Keyboard"], 3, "easy"),
        ("What does PDF stand for?", ["Portable Document Format", "Printed Data File", "Public Document Form", "Personal Disk File"], 0, "medium"),
        ("Which was the first satellite launched by India?", ["INSAT", "Aryabhata", "Rohini", "Bhaskara"], 1, "hard"),
        ("In which city is the ISRO headquarters located?", ["Hyderabad", "Chennai", "Bengaluru", "Mumbai"], 2, "medium"),
        ("Chandrayaan-3 landed near which region of the Moon?", ["North pole", "South pole", "Equator", "Far side centre"], 1, "hard"),
        ("Which language is used to style web pages?", ["Python", "CSS", "SQL", "Java"], 1, "medium"),
        ("What does AI stand for?", ["Artificial Intelligence", "Automatic Internet", "Advanced Input", "Applied Interface"], 0, "easy"),
        ("Which key deletes the character to the left of the cursor?", ["Delete", "Backspace", "Enter", "Tab"], 1, "easy"),
    ],
    "Sports": [
        ("How many players are there in a football team on the field?", ["9", "10", "11", "12"], 2, "easy"),
        ("Which country won the cricket World Cup in 2011?", ["Australia", "India", "Sri Lanka", "England"], 1, "medium"),
        ("Who is known as the Master Blaster in cricket?", ["Virat Kohli", "Sachin Tendulkar", "MS Dhoni", "Rahul Dravid"], 1, "easy"),
        ("In which sport is the term love used for a zero score?", ["Cricket", "Tennis", "Hockey", "Football"], 1, "medium"),
        ("How many rings are there in the Olympic logo?", ["4", "5", "6", "7"], 1, "easy"),
        ("Neeraj Chopra is famous for which sport?", ["Javelin throw", "Boxing", "Wrestling", "Shooting"], 0, "medium"),
        ("Where were the first modern Olympic Games held in 1896?", ["Paris", "Athens", "London", "Rome"], 1, "hard"),
        ("P. V. Sindhu is famous in which sport?", ["Tennis", "Badminton", "Hockey", "Chess"], 1, "easy"),
        ("How many players of a kabaddi team play on the court at a time?", ["5", "6", "7", "9"], 2, "medium"),
        ("Which country won the FIFA World Cup in 2022?", ["France", "Brazil", "Argentina", "Germany"], 2, "medium"),
    ],
}

TOPICS = list(QUESTION_BANK.keys())


def _build_seed():
    seed, seen = [], set()
    for topic, items in QUESTION_BANK.items():
        for text, options, correct, difficulty in items:
            if text in seen:
                continue
            seen.add(text)
            seed.append({"text": text, "options": options, "correct": correct,
                         "category": topic, "difficulty": difficulty})
    return seed


SEED_QUESTIONS = _build_seed()


def seed_if_empty():
    """Add any questions missing from the database (safe to run on every start)."""
    existing = {t for (t,) in db.session.query(Question.text).all()}
    added = False
    for q in SEED_QUESTIONS:
        if q["text"] in existing:
            continue
        a, b, c, d = q["options"]
        db.session.add(Question(
            text=q["text"], option_a=a, option_b=b, option_c=c, option_d=d,
            correct_index=q["correct"], category=q["category"], difficulty=q["difficulty"],
        ))
        added = True
    if added:
        db.session.commit()


def random_questions(count, include_answer=False, category=None):
    """Return `count` random questions as plain dicts (safe outside a DB session).
    Pass category="Science" (any topic in TOPICS) to get questions from one topic only."""
    query = Question.query
    if category:
        query = query.filter_by(category=category)
    all_q = query.all()
    random.shuffle(all_q)
    return [q.to_dict(include_answer=include_answer) for q in all_q[:count]]


def public(question_dict):
    """Strip the answer from a question dict."""
    return {k: v for k, v in question_dict.items() if k != "correct"}


def check_answer(question_id, choice):
    """Returns the correct index for a question, or None if unknown."""
    q = db.session.get(Question, int(question_id))
    return q.correct_index if q else None