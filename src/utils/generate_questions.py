import json
import random
import uuid
from enum import Enum
from pathlib import Path


class CategoryEnum(str, Enum):
    SCIENCE = "Science"
    HISTORY = "History"
    GEOGRAPHY = "Geography"
    TECHNOLOGY = "Technology"
    POP_CULTURE = "Pop Culture"
    LITERATURE = "Literature"
    LOGIC_REASONING = "Logic & Reasoning"
    WORLD_AFFAIRS = "World Affairs"
    SPORTS = "Sports"
    NATURE = "Nature"


EASY_QUESTIONS = [
    (
        "What is the capital of France?",
        ["Paris", "Berlin", "Rome", "Madrid"],
        "Paris",
        "Paris is the capital of France.",
    ),
    (
        "Which planet is known as the Red Planet?",
        ["Earth", "Mars", "Jupiter", "Venus"],
        "Mars",
        "Mars looks red due to iron oxide on its surface.",
    ),
    (
        "How many continents are there?",
        ["5", "6", "7", "8"],
        "7",
        "There are 7 continents on Earth.",
    ),
    (
        "What gas do humans need to breathe?",
        ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"],
        "Oxygen",
        "Humans need oxygen for respiration.",
    ),
    (
        "What color do you get when you mix red and blue?",
        ["Purple", "Green", "Orange", "Brown"],
        "Purple",
        "Red and blue make purple.",
    ),
    (
        "What is the largest mammal in the world?",
        ["Blue Whale", "Elephant", "Giraffe", "Hippopotamus"],
        "Blue Whale",
        "The Blue Whale is the largest animal known to have ever existed.",
    ),
    (
        "Which is the hottest planet in our solar system?",
        ["Mercury", "Venus", "Mars", "Jupiter"],
        "Venus",
        "Venus has the hottest surface temperature due to its thick atmosphere.",
    ),
    (
        "What is the main ingredient in chocolate?",
        ["Cocoa", "Sugar", "Milk", "Vanilla"],
        "Cocoa",
        "Chocolate is made primarily from cocoa beans.",
    ),
    (
        "Which is the fastest land animal?",
        ["Cheetah", "Lion", "Gazelle", "Leopard"],
        "Cheetah",
        "Cheetahs can run up to 70 mph.",
    ),
    (
        "What is the capital of Japan?",
        ["Tokyo", "Kyoto", "Osaka", "Seoul"],
        "Tokyo",
        "Tokyo is the capital and largest city of Japan.",
    ),
    (
        "What is the primary color of a banana?",
        ["Yellow", "Green", "Brown", "Red"],
        "Yellow",
        "Ripe bananas are typically yellow.",
    ),
    (
        "How many legs does a spider have?",
        ["6", "8", "10", "12"],
        "8",
        "Spiders are arachnids with 8 legs.",
    ),
    (
        "What is the largest organ in the human body?",
        ["Skin", "Heart", "Liver", "Brain"],
        "Skin",
        "The skin is the largest organ by surface area.",
    ),
    (
        "Which season comes after winter?",
        ["Spring", "Summer", "Fall", "Autumn"],
        "Spring",
        "Spring follows winter in the seasonal cycle.",
    ),
    (
        "What is the opposite of hot?",
        ["Cold", "Warm", "Cool", "Mild"],
        "Cold",
        "Cold is the opposite of hot on the temperature scale.",
    ),
    (
        "Which animal says 'moo'?",
        ["Cow", "Pig", "Sheep", "Horse"],
        "Cow",
        "Cows make the sound 'moo'.",
    ),
    (
        "What is the shape of a stop sign?",
        ["Octagon", "Square", "Circle", "Triangle"],
        "Octagon",
        "Stop signs have 8 sides.",
    ),
    (
        "Which fruit is associated with keeping the doctor away?",
        ["Apple", "Orange", "Banana", "Pear"],
        "Apple",
        "The saying goes 'an apple a day keeps the doctor away'.",
    ),
    (
        "What is the closest planet to the Sun?",
        ["Mercury", "Venus", "Earth", "Mars"],
        "Mercury",
        "Mercury is the first planet from the Sun.",
    ),
    (
        "What do plants need to grow?",
        ["Water", "Chocolate", "Salt", "Sugar"],
        "Water",
        "Plants need water for photosynthesis and growth.",
    ),
    (
        "Which direction does the Sun rise?",
        ["East", "West", "North", "South"],
        "East",
        "The Sun rises in the east and sets in the west.",
    ),
    (
        "What type of animal is a penguin?",
        ["Bird", "Fish", "Mammal", "Reptile"],
        "Bird",
        "Penguins are flightless birds.",
    ),
    ("How many days are in a week?", ["7", "5", "6", "8"], "7", "There are seven days in a week."),
    (
        "What do bees collect from flowers?",
        ["Nectar", "Water", "Seeds", "Leaves"],
        "Nectar",
        "Bees collect nectar to make honey.",
    ),
    (
        "Which meal is eaten in the morning?",
        ["Breakfast", "Lunch", "Dinner", "Snack"],
        "Breakfast",
        "Breakfast is the first meal of the day.",
    ),
    (
        "What color is grass?",
        ["Green", "Blue", "Red", "Yellow"],
        "Green",
        "Grass is typically green due to chlorophyll.",
    ),
    (
        "How many zeros are in one hundred?",
        ["2", "1", "3", "4"],
        "2",
        "The number 100 has two zeros.",
    ),
    (
        "What is the capital of China?",
        ["Beijing", "Shanghai", "Hong Kong", "Tokyo"],
        "Beijing",
        "Beijing is the capital of China.",
    ),
    (
        "Which animal has black and white stripes?",
        ["Zebra", "Lion", "Giraffe", "Elephant"],
        "Zebra",
        "Zebras have distinctive black and white stripes.",
    ),
    (
        "What do you use to write on paper?",
        ["Pencil", "Fork", "Spoon", "Plate"],
        "Pencil",
        "Pencils are writing instruments.",
    ),
    (
        "What is the largest continent?",
        ["Asia", "Africa", "Europe", "America"],
        "Asia",
        "Asia is Earth's largest continent.",
    ),
    (
        "Which planet is known as the Blue Planet?",
        ["Earth", "Mars", "Venus", "Neptune"],
        "Earth",
        "Earth appears blue from space due to its oceans.",
    ),
    (
        "What do humans breathe out?",
        ["Carbon Dioxide", "Oxygen", "Nitrogen", "Hydrogen"],
        "Carbon Dioxide",
        "Humans exhale carbon dioxide.",
    ),
    (
        "What are baby cats called?",
        ["Kittens", "Puppies", "Cubs", "Chicks"],
        "Kittens",
        "Baby cats are called kittens.",
    ),
    (
        "What color is a banana's peel before it's ripe?",
        ["Green", "Yellow", "Brown", "Red"],
        "Green",
        "Unripe bananas have green peels.",
    ),
    (
        "What is the main color of the sky on a clear day?",
        ["Blue", "Gray", "White", "Green"],
        "Blue",
        "The sky appears blue on clear days.",
    ),
    (
        "Which sense do you use to smell things?",
        ["Nose", "Eyes", "Ears", "Tongue"],
        "Nose",
        "The nose is used for smelling.",
    ),
    (
        "What do you call frozen water?",
        ["Ice", "Steam", "Vapor", "Snow"],
        "Ice",
        "Water becomes ice when frozen.",
    ),
    (
        "What is the name of our galaxy?",
        ["Milky Way", "Andromeda", "Jupiter", "Mars"],
        "Milky Way",
        "We live in the Milky Way galaxy.",
    ),
    (
        "What is the opposite of down?",
        ["Up", "Left", "Right", "Forward"],
        "Up",
        "Up is the opposite of down.",
    ),
    (
        "Which month comes after December?",
        ["January", "February", "March", "April"],
        "January",
        "January is the first month of the year.",
    ),
    (
        "What is a baby dog called?",
        ["Puppy", "Kitten", "Cub", "Calf"],
        "Puppy",
        "A baby dog is called a puppy.",
    ),
    (
        "What is the fastest way to travel between countries?",
        ["Airplane", "Car", "Bus", "Boat"],
        "Airplane",
        "Airplanes are the fastest mode of international travel.",
    ),
    (
        "Which animal is known as the king of the jungle?",
        ["Lion", "Tiger", "Elephant", "Giraffe"],
        "Lion",
        "Lions are often called kings of the jungle.",
    ),
    (
        "What gives plants their green color?",
        ["Chlorophyll", "Water", "Sunlight", "Soil"],
        "Chlorophyll",
        "Chlorophyll makes plants appear green.",
    ),
    (
        "Which way does the sun set?",
        ["West", "East", "North", "South"],
        "West",
        "The sun sets in the west.",
    ),
    (
        "What is the main ingredient in bread?",
        ["Flour", "Sugar", "Salt", "Butter"],
        "Flour",
        "Flour is the main ingredient in bread.",
    ),
    (
        "How many sides does a triangle have?",
        ["3", "4", "5", "6"],
        "3",
        "A triangle has three sides.",
    ),
    (
        "What color is a stop light when it's time to stop?",
        ["Red", "Yellow", "Green", "Blue"],
        "Red",
        "Red means stop in traffic signals.",
    ),
    (
        "Which season is the coldest?",
        ["Winter", "Spring", "Summer", "Fall"],
        "Winter",
        "Winter is typically the coldest season.",
    ),
    (
        "What is the opposite of night?",
        ["Day", "Evening", "Morning", "Noon"],
        "Day",
        "Day is the opposite of night.",
    ),
    (
        "What do fish use to breathe?",
        ["Gills", "Lungs", "Nose", "Mouth"],
        "Gills",
        "Fish breathe using gills.",
    ),
    (
        "What is the capital of Australia?",
        ["Canberra", "Sydney", "Melbourne", "Perth"],
        "Canberra",
        "Canberra is Australia's capital city.",
    ),
    (
        "Which planet is Earth's nearest neighbor?",
        ["Venus", "Mars", "Mercury", "Jupiter"],
        "Venus",
        "Venus is the closest planet to Earth.",
    ),
    (
        "What is the main function of roots in a plant?",
        ["Absorb water", "Make food", "Produce seeds", "Grow leaves"],
        "Absorb water",
        "Roots mainly absorb water and nutrients.",
    ),
    (
        "What kind of animal is a dolphin?",
        ["Mammal", "Fish", "Reptile", "Amphibian"],
        "Mammal",
        "Dolphins are marine mammals.",
    ),
    (
        "How many primary colors are there?",
        ["3", "4", "5", "6"],
        "3",
        "There are three primary colors.",
    ),
    (
        "What is the capital of Canada?",
        ["Ottawa", "Toronto", "Vancouver", "Montreal"],
        "Ottawa",
        "Ottawa is the capital of Canada.",
    ),
    (
        "Which is the smallest planet in our solar system?",
        ["Mercury", "Mars", "Venus", "Earth"],
        "Mercury",
        "Mercury is the smallest planet.",
    ),
    (
        "What is the hardest natural material?",
        ["Diamond", "Gold", "Iron", "Rock"],
        "Diamond",
        "Diamond is the hardest natural substance.",
    ),
]

MEDIUM_QUESTIONS = [
    (
        "Who invented the telephone?",
        ["Alexander Graham Bell", "Thomas Edison", "Nikola Tesla", "Isaac Newton"],
        "Alexander Graham Bell",
        "Bell invented the telephone in 1876.",
    ),
    (
        "What is the hardest natural substance?",
        ["Gold", "Iron", "Diamond", "Steel"],
        "Diamond",
        "Diamond is the hardest natural material.",
    ),
    (
        "Which ocean is the largest?",
        ["Atlantic", "Pacific", "Indian", "Arctic"],
        "Pacific",
        "The Pacific Ocean is the largest.",
    ),
    (
        "Who wrote 'Romeo and Juliet'?",
        ["Shakespeare", "Charles Dickens", "Hemingway", "Jane Austen"],
        "Shakespeare",
        "It was written by William Shakespeare.",
    ),
    (
        "What year did World War II end?",
        ["1940", "1942", "1945", "1948"],
        "1945",
        "World War II ended in 1945.",
    ),
    (
        "What is the chemical symbol for gold?",
        ["Au", "Ag", "Fe", "Cu"],
        "Au",
        "Au comes from the Latin word Aurum.",
    ),
    (
        "Who painted the Mona Lisa?",
        ["Leonardo da Vinci", "Michelangelo", "Raphael", "Van Gogh"],
        "Leonardo da Vinci",
        "Da Vinci painted it in the early 16th century.",
    ),
    (
        "What is the capital of Brazil?",
        ["Brasilia", "Rio de Janeiro", "São Paulo", "Salvador"],
        "Brasilia",
        "Brasilia became the capital in 1960.",
    ),
    (
        "Which country invented pizza?",
        ["Italy", "Greece", "France", "Spain"],
        "Italy",
        "Pizza originated in Naples, Italy.",
    ),
    (
        "What is the speed of light?",
        ["300,000 km/s", "200,000 km/s", "400,000 km/s", "500,000 km/s"],
        "300,000 km/s",
        "Light travels at 300,000 kilometers per second.",
    ),
    (
        "Who was the first woman to win a Nobel Prize?",
        ["Marie Curie", "Mother Teresa", "Jane Addams", "Pearl Buck"],
        "Marie Curie",
        "She won the Physics Prize in 1903.",
    ),
    (
        "What is the longest river in the world?",
        ["Nile", "Amazon", "Mississippi", "Yangtze"],
        "Nile",
        "The Nile River is 6,650 km long.",
    ),
    (
        "Which element is the most abundant in Earth's atmosphere?",
        ["Nitrogen", "Oxygen", "Carbon", "Hydrogen"],
        "Nitrogen",
        "Nitrogen makes up 78% of Earth's atmosphere.",
    ),
    (
        "What is the capital of South Korea?",
        ["Seoul", "Busan", "Incheon", "Daegu"],
        "Seoul",
        "Seoul is the capital and largest city.",
    ),
    (
        "Who composed the Fifth Symphony?",
        ["Beethoven", "Mozart", "Bach", "Tchaikovsky"],
        "Beethoven",
        "Beethoven composed it between 1804 and 1808.",
    ),
    (
        "What is the largest desert in the world?",
        ["Antarctica", "Sahara", "Arabian", "Gobi"],
        "Antarctica",
        "Antarctica is technically the world's largest desert.",
    ),
    (
        "Which planet has the most moons?",
        ["Jupiter", "Saturn", "Uranus", "Neptune"],
        "Jupiter",
        "Jupiter has 79 confirmed moons.",
    ),
    (
        "What is the main component of the Sun?",
        ["Hydrogen", "Helium", "Oxygen", "Carbon"],
        "Hydrogen",
        "The Sun is composed mostly of hydrogen.",
    ),
    (
        "Who discovered penicillin?",
        ["Alexander Fleming", "Louis Pasteur", "Robert Koch", "Joseph Lister"],
        "Alexander Fleming",
        "Fleming discovered it in 1928.",
    ),
    (
        "What is the smallest bone in the human body?",
        ["Stapes", "Femur", "Radius", "Tibia"],
        "Stapes",
        "The stapes is in the middle ear.",
    ),
    (
        "Which country has the most islands?",
        ["Sweden", "Norway", "Finland", "Denmark"],
        "Sweden",
        "Sweden has over 267,570 islands.",
    ),
    (
        "What year did the Berlin Wall fall?",
        ["1989", "1991", "1987", "1985"],
        "1989",
        "The Berlin Wall fell on November 9, 1989.",
    ),
    (
        "Who wrote '1984'?",
        ["George Orwell", "Aldous Huxley", "Ray Bradbury", "H.G. Wells"],
        "George Orwell",
        "Orwell published it in 1949.",
    ),
    (
        "What is the deepest point on Earth?",
        ["Mariana Trench", "Puerto Rico Trench", "Java Trench", "Tonga Trench"],
        "Mariana Trench",
        "It's about 11,034 meters deep.",
    ),
    (
        "Which element has the atomic number 1?",
        ["Hydrogen", "Helium", "Lithium", "Carbon"],
        "Hydrogen",
        "Hydrogen is the first element.",
    ),
    (
        "What is the largest bird in the world?",
        ["Ostrich", "Emu", "Cassowary", "Rhea"],
        "Ostrich",
        "Ostriches can reach 9 feet in height.",
    ),
    (
        "Who painted 'The Starry Night'?",
        ["Van Gogh", "Monet", "Picasso", "Da Vinci"],
        "Van Gogh",
        "Van Gogh painted it in 1889.",
    ),
    (
        "What is the capital of Egypt?",
        ["Cairo", "Alexandria", "Giza", "Luxor"],
        "Cairo",
        "Cairo is the largest city in the Arab world.",
    ),
    (
        "Which instrument has 88 keys?",
        ["Piano", "Organ", "Harpsichord", "Synthesizer"],
        "Piano",
        "A standard piano has 88 keys.",
    ),
    (
        "What is the largest species of shark?",
        ["Whale Shark", "Great White", "Hammerhead", "Tiger Shark"],
        "Whale Shark",
        "Whale sharks can grow up to 40 feet.",
    ),
    (
        "Who was the first person to walk on the moon?",
        ["Neil Armstrong", "Buzz Aldrin", "Yuri Gagarin", "John Glenn"],
        "Neil Armstrong",
        "This happened on July 20, 1969.",
    ),
    (
        "What is the capital of Russia?",
        ["Moscow", "St. Petersburg", "Kiev", "Minsk"],
        "Moscow",
        "Moscow is Russia's capital and largest city.",
    ),
    (
        "Which country invented gunpowder?",
        ["China", "Japan", "Korea", "Mongolia"],
        "China",
        "It was invented in 9th century China.",
    ),
    (
        "What is the largest organ inside the human body?",
        ["Liver", "Brain", "Heart", "Lungs"],
        "Liver",
        "The liver is the largest internal organ.",
    ),
    (
        "Who painted the ceiling of the Sistine Chapel?",
        ["Michelangelo", "Leonardo da Vinci", "Raphael", "Botticelli"],
        "Michelangelo",
        "He painted it between 1508 and 1512.",
    ),
    (
        "What is the second most abundant element in the universe?",
        ["Helium", "Oxygen", "Carbon", "Nitrogen"],
        "Helium",
        "After hydrogen, helium is most abundant.",
    ),
    (
        "Which mountain range is the longest in the world?",
        ["Andes", "Himalayas", "Rockies", "Alps"],
        "Andes",
        "The Andes are about 7,000 km long.",
    ),
    (
        "What is the most spoken language in the world?",
        ["Mandarin", "English", "Spanish", "Hindi"],
        "Mandarin",
        "Mandarin has the most native speakers.",
    ),
    (
        "Who developed the theory of evolution?",
        ["Charles Darwin", "Gregor Mendel", "Louis Pasteur", "Alexander Fleming"],
        "Charles Darwin",
        "Published 'Origin of Species' in 1859.",
    ),
    (
        "What is the smallest country in the world?",
        ["Vatican City", "Monaco", "Nauru", "San Marino"],
        "Vatican City",
        "Vatican City is 0.44 square kilometers.",
    ),
    (
        "Which element has the symbol 'Fe'?",
        ["Iron", "Silver", "Gold", "Copper"],
        "Iron",
        "Fe comes from the Latin word Ferrum.",
    ),
    (
        "What is the fastest bird in the world?",
        ["Peregrine Falcon", "Eagle", "Hawk", "Swift"],
        "Peregrine Falcon",
        "Can dive at speeds over 240 mph.",
    ),
    (
        "Who wrote 'The Great Gatsby'?",
        ["F. Scott Fitzgerald", "Ernest Hemingway", "John Steinbeck", "Mark Twain"],
        "F. Scott Fitzgerald",
        "Published in 1925.",
    ),
    (
        "What is the largest moon in our solar system?",
        ["Ganymede", "Titan", "Europa", "Io"],
        "Ganymede",
        "Ganymede is Jupiter's largest moon.",
    ),
    (
        "Which country gifted the Statue of Liberty to the US?",
        ["France", "England", "Italy", "Spain"],
        "France",
        "It was a gift in 1886.",
    ),
    (
        "What is the most abundant metal in Earth's crust?",
        ["Aluminum", "Iron", "Copper", "Gold"],
        "Aluminum",
        "Aluminum makes up about 8% of Earth's crust.",
    ),
    (
        "Who invented the light bulb?",
        ["Thomas Edison", "Nikola Tesla", "Alexander Graham Bell", "Benjamin Franklin"],
        "Thomas Edison",
        "Edison patented it in 1879.",
    ),
    (
        "What is the largest type of penguin?",
        ["Emperor", "King", "Gentoo", "Adelie"],
        "Emperor",
        "Can grow up to 4 feet tall.",
    ),
    (
        "Which planet rotates clockwise?",
        ["Venus", "Mars", "Mercury", "Jupiter"],
        "Venus",
        "Venus rotates opposite to most planets.",
    ),
    (
        "What is the hardest working muscle in the body?",
        ["Heart", "Jaw", "Leg", "Arm"],
        "Heart",
        "The heart beats about 100,000 times daily.",
    ),
    (
        "Who painted 'The Last Supper'?",
        ["Leonardo da Vinci", "Michelangelo", "Raphael", "Botticelli"],
        "Leonardo da Vinci",
        "Completed around 1498.",
    ),
    (
        "What is the largest volcano in the solar system?",
        ["Olympus Mons", "Mauna Loa", "Mount Everest", "Kilimanjaro"],
        "Olympus Mons",
        "Located on Mars.",
    ),
    (
        "Which country invented paper?",
        ["China", "Egypt", "India", "Greece"],
        "China",
        "Invented during the Han Dynasty.",
    ),
    (
        "What is the most common blood type?",
        ["O+", "A+", "B+", "AB+"],
        "O+",
        "About 38% of people have O+ blood.",
    ),
    (
        "Who wrote 'War and Peace'?",
        ["Leo Tolstoy", "Fyodor Dostoevsky", "Anton Chekhov", "Ivan Turgenev"],
        "Leo Tolstoy",
        "Published between 1865 and 1869.",
    ),
    (
        "What is the largest moon of Saturn?",
        ["Titan", "Enceladus", "Mimas", "Rhea"],
        "Titan",
        "Titan is larger than Mercury.",
    ),
    (
        "Which country invented chess?",
        ["India", "China", "Persia", "Russia"],
        "India",
        "Originated in India around 600 AD.",
    ),
    (
        "What is the strongest muscle in the human body?",
        ["Masseter", "Biceps", "Quadriceps", "Gluteus Maximus"],
        "Masseter",
        "The jaw muscle is pound-for-pound strongest.",
    ),
    (
        "Who discovered electricity?",
        ["Benjamin Franklin", "Thomas Edison", "Nikola Tesla", "Michael Faraday"],
        "Benjamin Franklin",
        "Famous kite experiment in 1752.",
    ),
    (
        "What is the largest species of tree?",
        ["Giant Sequoia", "Redwood", "Cedar", "Pine"],
        "Giant Sequoia",
        "Can grow over 300 feet tall.",
    ),
]

HARD_QUESTIONS = [
    (
        "What is the capital of Iceland?",
        ["Reykjavik", "Helsinki", "Oslo", "Copenhagen"],
        "Reykjavik",
        "Reykjavik is the capital and largest city of Iceland.",
    ),
    (
        "Who developed the theory of general relativity?",
        ["Einstein", "Newton", "Bohr", "Planck"],
        "Einstein",
        "Albert Einstein developed it in 1915.",
    ),
    (
        "Which element has the chemical symbol 'Au'?",
        ["Silver", "Gold", "Copper", "Argon"],
        "Gold",
        "Au stands for Aurum, Latin for gold.",
    ),
    (
        "What was the first man-made satellite?",
        ["Sputnik 1", "Apollo 11", "Voyager 1", "Hubble"],
        "Sputnik 1",
        "Launched by the USSR in 1957.",
    ),
    (
        "What language has the most native speakers?",
        ["English", "Mandarin", "Spanish", "Hindi"],
        "Mandarin",
        "Mandarin Chinese has the most native speakers.",
    ),
    (
        "What is the rarest naturally occurring element on Earth?",
        ["Astatine", "Francium", "Plutonium", "Uranium"],
        "Astatine",
        "Only 28.3 grams exist in Earth's crust.",
    ),
    (
        "Which particle has a positive charge and is found in the nucleus?",
        ["Proton", "Electron", "Neutron", "Positron"],
        "Proton",
        "Protons have a charge of +1.",
    ),
    (
        "What is the most expensive spice by weight?",
        ["Saffron", "Vanilla", "Cardamom", "Cinnamon"],
        "Saffron",
        "Can cost up to $11,000 per pound.",
    ),
    (
        "Which philosopher said 'I think, therefore I am'?",
        ["Descartes", "Plato", "Aristotle", "Socrates"],
        "Descartes",
        "From his work 'Discourse on the Method'.",
    ),
    (
        "What is the smallest known prime number that is over 1000 digits long?",
        ["M2203", "M1279", "M521", "M607"],
        "M2203",
        "Mersenne prime discovered in 1952.",
    ),
    (
        "What is the name of the longest known cave system on Earth?",
        ["Mammoth Cave", "Son Doong", "Jewel Cave", "Sistema Sac Actun"],
        "Mammoth Cave",
        "Over 400 miles mapped in Kentucky.",
    ),
    (
        "Which element was the last naturally occurring one to be discovered?",
        ["Francium", "Uranium", "Plutonium", "Radium"],
        "Francium",
        "Discovered by Marguerite Perey in 1939.",
    ),
    (
        "What is the half-life of Carbon-14?",
        ["5,730 years", "4,730 years", "6,730 years", "3,730 years"],
        "5,730 years",
        "Used in radiocarbon dating.",
    ),
    (
        "Who proved that the Earth revolves around the Sun?",
        ["Copernicus", "Galileo", "Kepler", "Newton"],
        "Copernicus",
        "Published his theory in 1543.",
    ),
    (
        "What is the most complicated known organ in the universe?",
        ["Human Brain", "Dolphin Brain", "Quantum Computer", "Supercomputer"],
        "Human Brain",
        "Contains 86 billion neurons.",
    ),
    (
        "What percentage of the universe is dark matter?",
        ["27%", "15%", "35%", "42%"],
        "27%",
        "Dark matter makes up 27% of the universe.",
    ),
    (
        "Which ancient wonder was actually a lighthouse?",
        ["Pharos", "Colossus", "Mausoleum", "Gardens"],
        "Pharos",
        "The Lighthouse of Alexandria.",
    ),
    (
        "What is the fastest-spinning known pulsar?",
        ["PSR J1748-2446ad", "Crab Pulsar", "Vela Pulsar", "PSR B1257+12"],
        "PSR J1748-2446ad",
        "Spins 716 times per second.",
    ),
    (
        "Which civilization invented the number zero?",
        ["Maya", "Arabs", "Indians", "Chinese"],
        "Maya",
        "Developed independently by the Maya.",
    ),
    (
        "What is the deepest hole ever drilled by humans?",
        ["Kola Superdeep", "Sakhalin-I", "Deepwater Horizon", "BD-04"],
        "Kola Superdeep",
        "Reaches 12,262 meters deep.",
    ),
    (
        "Which element has the highest melting point?",
        ["Tungsten", "Carbon", "Titanium", "Platinum"],
        "Tungsten",
        "Melts at 3,422°C (6,192°F).",
    ),
    (
        "What is the smallest known star?",
        ["EBLM J0555-57Ab", "Proxima Centauri", "TRAPPIST-1", "Barnard's Star"],
        "EBLM J0555-57Ab",
        "Slightly larger than Saturn.",
    ),
    (
        "Who first calculated the circumference of the Earth?",
        ["Eratosthenes", "Ptolemy", "Aristotle", "Archimedes"],
        "Eratosthenes",
        "Calculated in 240 BC.",
    ),
    (
        "What is the most abundant protein in the human body?",
        ["Collagen", "Keratin", "Hemoglobin", "Myosin"],
        "Collagen",
        "Makes up 30% of body protein.",
    ),
    (
        "Which particle carries the strong nuclear force?",
        ["Gluon", "Photon", "W Boson", "Z Boson"],
        "Gluon",
        "Binds quarks together.",
    ),
    (
        "What is the largest known bacterium?",
        ["Thiomargarita magnifica", "E. coli", "B. subtilis", "C. crescentus"],
        "Thiomargarita magnifica",
        "Visible to naked eye.",
    ),
    (
        "Who developed quantum mechanics?",
        ["Heisenberg", "Einstein", "Bohr", "Schrödinger"],
        "Heisenberg",
        "Matrix mechanics in 1925.",
    ),
    (
        "What is the oldest known living thing on Earth?",
        ["Pando", "Great Basin Bristlecone", "Antarctic Glass Sponge", "Posidonia"],
        "Pando",
        "Clone colony 80,000 years old.",
    ),
    (
        "Which element has the highest specific heat capacity?",
        ["Hydrogen", "Water", "Helium", "Lithium"],
        "Hydrogen",
        "14.304 J/g·K at room temperature.",
    ),
    (
        "What is the most precisely measured physical constant?",
        ["Rydberg Constant", "Fine Structure", "Planck's Constant", "Speed of Light"],
        "Rydberg Constant",
        "Known to 12 decimal places.",
    ),
    (
        "Which ancient city is considered the oldest continuously inhabited one?",
        ["Damascus", "Jericho", "Athens", "Jerusalem"],
        "Damascus",
        "Inhabited since 11,000 BCE.",
    ),
    (
        "What is the largest known impact crater on Earth?",
        ["Vredefort", "Chicxulub", "Sudbury", "Manicouagan"],
        "Vredefort",
        "300 km wide in South Africa.",
    ),
    (
        "Who first synthesized diamondoids?",
        ["Vladimir Prelog", "Robert Woodward", "Leopold Ruzicka", "Emil Fischer"],
        "Vladimir Prelog",
        "Synthesized in 1941.",
    ),
    (
        "What is the most efficient known solar cell material?",
        ["Gallium Arsenide", "Silicon", "Perovskite", "Cadmium Telluride"],
        "Gallium Arsenide",
        "47.1% efficiency.",
    ),
    (
        "Which molecule is responsible for protein synthesis?",
        ["Ribosome", "DNA", "tRNA", "mRNA"],
        "Ribosome",
        "Translates mRNA to proteins.",
    ),
    (
        "What is the largest known prime number?",
        ["M82589933", "M77232917", "M74207281", "M57885161"],
        "M82589933",
        "Discovered December 21, 2018.",
    ),
    (
        "Who discovered the neutron?",
        ["James Chadwick", "Ernest Rutherford", "Niels Bohr", "Marie Curie"],
        "James Chadwick",
        "Discovered in 1932.",
    ),
    (
        "What is the most abundant isotope in the universe?",
        ["Hydrogen-1", "Helium-4", "Carbon-12", "Oxygen-16"],
        "Hydrogen-1",
        "Makes up 75% of visible matter.",
    ),
    (
        "Which enzyme repairs DNA?",
        ["DNA Polymerase", "RNA Polymerase", "Helicase", "Ligase"],
        "DNA Polymerase",
        "Fixes damaged DNA strands.",
    ),
    (
        "What is the strongest known magnetic field in the universe?",
        ["Magnetar", "Pulsar", "Black Hole", "Neutron Star"],
        "Magnetar",
        "Fields up to 10^15 Gauss.",
    ),
    (
        "Who first described quantum entanglement?",
        ["Einstein", "Bohr", "Schrödinger", "Heisenberg"],
        "Einstein",
        "EPR paradox paper in 1935.",
    ),
    (
        "What is the largest known exoplanet?",
        ["HAT-P-67 b", "WASP-17b", "HD 100546 b", "ROXs 42Bb"],
        "HAT-P-67 b",
        "2.08 times Jupiter's radius.",
    ),
    (
        "Which particle was the last to be discovered in the Standard Model?",
        ["Higgs Boson", "Top Quark", "Tau Neutrino", "Z Boson"],
        "Higgs Boson",
        "Discovered in 2012 at CERN.",
    ),
    (
        "What is the most complex known chemical reaction in nature?",
        ["Photosynthesis", "Krebs Cycle", "Glycolysis", "Beta Oxidation"],
        "Photosynthesis",
        "Multiple complex steps.",
    ),
    (
        "Who first described the double helix structure of DNA?",
        ["Watson and Crick", "Franklin", "Pauling", "Wilkins"],
        "Watson and Crick",
        "Published in 1953.",
    ),
    (
        "What is the longest known protein in the human body?",
        ["Titin", "Dystrophin", "Nebulin", "Obscurin"],
        "Titin",
        "Contains 33,000 amino acids.",
    ),
    (
        "Which civilization first used the concept of zero in mathematics?",
        ["Babylonians", "Greeks", "Romans", "Egyptians"],
        "Babylonians",
        "Used as a placeholder in 300 BC.",
    ),
    (
        "What is the most efficient known enzyme?",
        ["Catalase", "Carbonic Anhydrase", "ATP Synthase", "DNA Polymerase"],
        "Catalase",
        "Processes millions per second.",
    ),
    (
        "Who developed the first quantum computer?",
        ["IBM", "Google", "D-Wave", "Microsoft"],
        "D-Wave",
        "First commercial quantum computer.",
    ),
    (
        "What is the smallest known virus?",
        ["Porcine Circovirus", "Bacteriophage", "Poliovirus", "Rhinovirus"],
        "Porcine Circovirus",
        "Only 17 nanometers.",
    ),
    (
        "Which element has the highest electron affinity?",
        ["Chlorine", "Fluorine", "Oxygen", "Nitrogen"],
        "Chlorine",
        "349 kJ/mol electron affinity.",
    ),
    (
        "What is the most precise atomic clock?",
        ["Strontium Clock", "Cesium Clock", "Hydrogen Maser", "Optical Lattice"],
        "Strontium Clock",
        "Accurate to 10^-19 seconds.",
    ),
    (
        "Who first described the uncertainty principle?",
        ["Heisenberg", "Bohr", "Schrödinger", "Planck"],
        "Heisenberg",
        "Published in 1927.",
    ),
    (
        "What is the largest known molecule?",
        ["Chromosome 1", "PG5", "Titin", "DNA"],
        "Chromosome 1",
        "Contains 249 million base pairs.",
    ),
    (
        "Which particle travels at exactly the speed of light?",
        ["Photon", "Neutrino", "Electron", "Tachyon"],
        "Photon",
        "Always moves at c.",
    ),
    (
        "What is the oldest known written language?",
        ["Cuneiform", "Hieroglyphs", "Oracle Bone", "Linear A"],
        "Cuneiform",
        "Developed around 3200 BCE.",
    ),
    (
        "Who discovered nuclear fission?",
        ["Otto Hahn", "Marie Curie", "Enrico Fermi", "Ernest Rutherford"],
        "Otto Hahn",
        "Discovered in 1938.",
    ),
    (
        "What is the most abundant protein on Earth?",
        ["RuBisCO", "Collagen", "Keratin", "Actin"],
        "RuBisCO",
        "Found in all photosynthetic organisms.",
    ),
    (
        "Which civilization first used steel?",
        ["Hittites", "Chinese", "Indians", "Persians"],
        "Hittites",
        "Around 1400 BCE.",
    ),
    (
        "What is the most accurate measurement device ever made?",
        ["LIGO", "Atomic Clock", "Mass Spectrometer", "Electron Microscope"],
        "LIGO",
        "Can detect 10^-19 meter changes.",
    ),
]


def generate_questions(total: int = 500) -> list[dict]:
    """Generate a randomized dataset of quiz questions."""
    dataset: list[dict] = []

    # Difficulty distribution - ensuring at least 56 questions of each type get used
    easy_count, medium_count, hard_count = 170, 170, 160

    for _ in range(easy_count):
        q = random.choice(EASY_QUESTIONS)
        dataset.append(_build_question(q, "easy"))

    for _ in range(medium_count):
        q = random.choice(MEDIUM_QUESTIONS)
        dataset.append(_build_question(q, "medium"))

    for _ in range(hard_count):
        q = random.choice(HARD_QUESTIONS)
        dataset.append(_build_question(q, "hard"))

    random.shuffle(dataset)
    return dataset


def _build_question(template: tuple, difficulty: str) -> dict:
    """Build a question dict with UUID and random category."""
    text, options, correct, explanation = template
    return {
        "id": str(uuid.uuid4()),
        "category": random.choice(list(CategoryEnum)).value,
        "difficulty": difficulty,
        "text": text,
        "options": options,
        "correct_answer": correct,
        "explanation": explanation,
    }


def save_to_json(data: list[dict], file_path: str = "src/data/questions.json") -> None:
    """Save questions to a JSON file."""
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"✅ Generated {len(data)} questions at {file_path}")


if __name__ == "__main__":
    dataset = generate_questions()
    save_to_json(dataset)
