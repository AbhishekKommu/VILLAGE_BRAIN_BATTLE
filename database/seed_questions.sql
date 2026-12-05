-- Sample questions. The app also seeds these automatically when the table is empty.
INSERT INTO questions (text, option_a, option_b, option_c, option_d, correct_index, category, difficulty) VALUES
  ('Which crop is grown in flooded fields called paddies?', 'Wheat', 'Rice', 'Maize', 'Barley', 1, 'Farming', 'easy'),
  ('Which animal gives us the most milk in Indian villages?', 'Goat', 'Horse', 'Buffalo', 'Camel', 2, 'Farming', 'easy'),
  ('What is the gas that plants take in from the air?', 'Oxygen', 'Nitrogen', 'Carbon dioxide', 'Hydrogen', 2, 'Science', 'easy'),
  ('Which planet is known as the Red Planet?', 'Venus', 'Mars', 'Jupiter', 'Saturn', 1, 'Science', 'easy'),
  ('How many days are there in a leap year?', '364', '365', '366', '367', 2, 'General', 'easy'),
  ('Which river is called the Ganga of the South?', 'Godavari', 'Krishna', 'Kaveri', 'Tungabhadra', 0, 'Geography', 'medium'),
  ('Which festival is called the festival of harvest in Andhra Pradesh?', 'Diwali', 'Sankranti', 'Holi', 'Onam', 1, 'Culture', 'easy'),
  ('What is the capital city of India?', 'Mumbai', 'Kolkata', 'New Delhi', 'Chennai', 2, 'Geography', 'easy'),
  ('Which part of a plant absorbs water from the soil?', 'Leaf', 'Flower', 'Stem', 'Root', 3, 'Science', 'easy'),
  ('Who is known as the Father of the Nation in India?', 'Jawaharlal Nehru', 'Mahatma Gandhi', 'Subhas Chandra Bose', 'Sardar Patel', 1, 'History', 'easy'),
  ('Which is the largest mammal on Earth?', 'Elephant', 'Blue whale', 'Giraffe', 'Hippopotamus', 1, 'Science', 'easy'),
  ('What do bees make?', 'Silk', 'Honey', 'Wax paper', 'Jam', 1, 'Nature', 'easy'),
  ('Which season brings the monsoon rains to India?', 'Winter', 'Summer', 'Rainy season', 'Spring', 2, 'Geography', 'easy'),
  ('How many colours are there in a rainbow?', '5', '6', '7', '8', 2, 'Nature', 'easy'),
  ('Which tool is traditionally used to plough a field?', 'Hammer', 'Plough', 'Saw', 'Spade only', 1, 'Farming', 'easy'),
  ('What is 12 multiplied by 12?', '124', '132', '144', '154', 2, 'Maths', 'easy');
