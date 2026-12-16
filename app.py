import json
import os
import re
import unicodedata
import uuid
from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="English 9 – First Term Test Revision (LTT & TP)",
    page_icon="📘",
    layout="wide",
)

QUESTION_BANKS = {'LTT': {'label': 'LTT – Lý Thái Tổ (Unit 1 – Unit 5)',
         'parts': ['Tất cả (Full đề)', 'I. Language Focus', 'II. Reading', 'III. Writing'],
         'mcq': [{'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '1. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['slowly', 'downtown', 'power', 'crowded'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '2. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['artisan', 'attraction', 'handicraft', 'establish'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '3. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['sailed', 'climbed', 'participated', 'played'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '4. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['shoulder', 'around', 'outdoor', 'council'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '5. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['lack', 'fragrance', 'carry', 'tram'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '6. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['country', 'council', 'countable', 'mountain'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '7. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['marry', 'garbage', 'relax', 'cattle'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '8. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['craft', 'hand', 'pass', 'garbage'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '9. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['marry', 'chart', 'cattle', 'chat'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '10. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['unhealthy', 'human', 'vehicle', 'behave'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '11. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['standard', 'natural', 'factor', 'potato'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Pronunciation – Choose the word whose underlined part is pronounced differently',
                  'q': '12. Choose the word whose underlined part is pronounced differently.',
                  'opts': ['missed', 'lighted', 'shipped', 'picked'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '13. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['function', 'bustling', 'downtown', 'deadline'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '14. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['community', 'preserve', 'congested', 'takeaway'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '15. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['promote', 'structure', 'observe', 'preserve'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '16. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['competition', 'priority', 'electrician', 'entertainment'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '17. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['shorten', 'prevent', 'protect', 'preserve'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '18. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['suburb', 'downtown', 'complex', 'campus'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '19. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['fragrance', 'downtown', 'pricey', 'complex'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '20. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['fragrance', 'fruitful', 'release', 'friendship'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '21. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['handicraft', 'assignment', 'counsellor', 'monument'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Stress – Choose the word which has the syllable stressed differently',
                  'q': '22. Choose the word which has the syllable stressed differently from the others.',
                  'opts': ['handicraft', 'collector', 'department', 'opinion'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "23. This vase is a beautiful piece of ______. It's made of clay dug from our river banks.",
                  'opts': ['pottery', 'drum', 'basket', 'painting'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '24. The downtown area is ______ with restaurants, shops, and entertainment venues.',
                  'opts': ['peaceful', 'bustling', 'empty', 'silent'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '25. Air pollution also has a bad ______ on the environment in the big cities.',
                  'opts': ['influential', 'influence', 'influences', 'influentially'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '26. Do you know ______ to find artisans to learn how to make handmade textiles?',
                  'opts': ['when', 'where', 'what', 'who'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '27. We are ______ a project on teen pressure at the moment.',
                  'opts': ['carrying out', 'taking up', 'cutting down on', 'getting around'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '28. Harry: "How was your holiday in Sydney, Sam?" – Sam: "______"',
                  'opts': ['I had a great time, thanks.', "Sure, I'd love to.", "I'm afraid you can't.", "That's a good idea, thanks."],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '29. This restaurant serves ______ of Italy such as lasagna and risotto.',
                  'opts': ['speciality dish', 'speciality food', 'special dish', 'special things'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '30. I used to live in the ______ area, but I moved to a quiet suburb two years ago.',
                  'opts': ['downtown', 'underground', 'outskirts', 'village'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '31. James is quite easy-going. He can ______ many types of people.',
                  'opts': ['keep up with', 'come up with', 'run out of', 'get on well with'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '32. My mum wishes buses ______ so overcrowded during the rush hour.',
                  'opts': ['are not', "won't be", 'were not', 'was not'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '33. If you train harder in three months, you ______ run a marathon.',
                  'opts': ['must', 'might not', 'can', 'should not'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "34. She didn't tell me where ______ in the library or in the lab.",
                  'opts': ['meet', 'meets', 'meeting', 'to meet'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '35. Skilled artisans in our community create beautiful ______ including pottery, textiles, and wooden carvings.',
                  'opts': ['electricity', 'hobbies', 'interests', 'handicrafts'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '36. The house was ______, but filled with happy memories.',
                  'opts': ['dessert', 'starter', 'full', 'basic'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '37. Being ______ helps teens recognize their emotions and cope with stress.',
                  'opts': ['self-disciplined', 'stressed out', 'self-aware', 'well-balanced'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '38. If you park your car in the wrong place, you ______ pay a fine.',
                  'opts': ['were', 'should', 'would', 'must'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '39. When I see the kids playing football, I almost wish I ______ their age again.',
                  'opts': ['was', 'am', 'would be', 'could be'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '40. The more invaluable world heritages are to humanity, ______.',
                  'opts': ['the more protected and preserving they are',
                           'the more they are protected and preserved',
                           'the more they have people protect and preserve',
                           'the more people make them protect and preserve'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '41. The local market sells handmade crafts that show the ______ culture of our community.',
                  'opts': ['origin', 'originally', 'originate', 'original'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "42. It's not always ______ on the metro because pickpocketing sometimes takes place.",
                  'opts': ['dangerous', 'crowded', 'safe', 'bustling'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '43. The coach explained when ______ for the best results.',
                  'opts': ['to exercising', 'will exercise', 'to exercise', 'exercising'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '44. The more people who use buses, ______ it is for the environment.',
                  'opts': ['the better', 'the best', 'better', 'more good'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '45. Yesterday, the students ______ an excursion to the local museum to learn about ancient civilizations.',
                  'opts': ['take', 'have taken', 'took', 'will take'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "46. I wish I ______ Minh's phone number.",
                  'opts': ['know', 'knew', 'will know', 'known'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '47. The libraries and parks are examples of ______ in our local area.',
                  'opts': ['shops', 'houses', 'buildings', 'facilities'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '48. A new entertainment ______ is under construction and is expected to open next year.',
                  'opts': ['business', 'centre', 'community', 'quality'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '49. The old town has been ______ as a UNESCO World Heritage site.',
                  'opts': ['preserved', 'protected', 'named', 'recognized'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '50. The teacher explained to the students how ______ stress during the exam preparation.',
                  'opts': ['to reduce', 'reduced', 'reduces', 'reducing'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '51. The later it gets at night, the ______ it becomes.',
                  'opts': ['cold', 'more cold', 'colder', 'coldest'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '52. If you want to attend the course, you ______ pass the examination.',
                  'opts': ['has to', 'have to', 'had to', 'could'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '53. The garbage ______ comes every Friday to pick up our trash.',
                  'opts': ['worker', 'collector', 'officer', 'assistant'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '54. She wishes she ______ enough money to travel around the world.',
                  'opts': ['will have', 'has', 'had', 'would have'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '55. The school managers give ______ to improving education quality. They consider it more important than anything '
                       'else.',
                  'opts': ['priority', 'help', 'support', 'way'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '56. I wonder ______ to receive the package, today or tomorrow.',
                  'opts': ['what', 'where', 'when', 'why'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "57. If you cough and don't feel well, you ______ consult a doctor.",
                  'opts': ['may', 'would', 'might', 'should'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '58. Mai ______ a video last night when I called her.',
                  'opts': ['was watching', 'watched', 'is watching', 'watches'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "59. There is a big ______ site near my house, so it's very noisy.",
                  'opts': ['construction', 'construct', 'constructing', 'constructed'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '60. The longer the talk about the matter is, ______.',
                  'opts': ['the situation seems worse',
                           'the worse seem the situation',
                           'the worse the situation seems',
                           'the situation seems the worst'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '61. The committee has ______ a survey of parking problems in residential areas.',
                  'opts': ['cut down', 'come around', 'worked out', 'carried out'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '62. I wonder who ______ for advice, my teacher or my parents.',
                  'opts': ['asked', 'is asking', 'asks', 'to ask'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '63. All of us ______ all day on Saturday because we had to finish the project by Monday.',
                  'opts': ['are working', 'were working', 'worked', 'have worked'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '64. I wish he ______ complaining about his parents and had a heart-to-heart conversation with them.',
                  'opts': ['will stop', 'stops', 'has stopped', 'stopped'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '65. We need a lot of effort to safeguard and preserve our ______.',
                  'opts': ['heritage', 'take away', 'promotion', 'structure'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '66. The villagers are trying to ______ the process of making pottery to increase production.',
                  'opts': ['extend', 'lengthen', 'decrease', 'shorten'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "67. It's important to find a quiet place to study, free from loud noises or other ______.",
                  'opts': ['instructions', 'connections', 'distractions', 'attractions'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '68. He ______ in this company for five years.',
                  'opts': ['worked', 'has worked', 'have worked', 'is working'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "69. They don't know ______ to preserve the natural beauty of their region.",
                  'opts': ['what', 'who', 'where', 'how'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '70. They ran ______ of bread when I went to the local bakery yesterday.',
                  'opts': ['out', 'down', 'around', 'back'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '71. The roads in this city are narrow, so ______ often occurs at rush hour.',
                  'opts': ['traffic light', 'traffic safety', 'traffic flow', 'traffic congestion'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "72. ______ is the person who takes people's rubbish away.",
                  'opts': ['Garbage collector', 'Firefighter', 'Electrician', 'Police officer'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': "73. Let's ______ the neighbourhood and see if there's a park nearby.",
                  'opts': ['find out', 'look around', 'go out', 'pass down'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '74. The lorry ______ very fast when it hit our car.',
                  'opts': ['goes', 'is going', 'went', 'was going'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '75. This is the first time I ______ this kind of food.',
                  'opts': ['eat', 'ate', 'have eaten', 'am eating'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '76. The more frequently I exercise, ______ I feel.',
                  'opts': ['more healthy', 'the more healthy', 'healthier', 'the healthier'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '77. When we lived in Russia, we often used to go to work by ______, which we travelled under the ground.',
                  'opts': ['sky train', 'metro', 'private car', 'public buses'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '78. Mr Buong lives in the ______, but he works in the city centre, so it takes him 30 minutes to go to work.',
                  'opts': ['suburbs', 'downtown', 'buildings', 'small house'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '79. If you have free time, you should ______ some of your friends.',
                  'opts': ['hang out with', 'come down with', 'catch up with', 'get on with'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '80. Tina and Chris ______ together as a couple for over five years.',
                  'opts': ['were', 'are', 'will be', 'have been'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '81. We ______ in the park when it suddenly started raining.',
                  'opts': ['are walking', 'walk', 'were walking', 'will walk'],
                  'ans': 2},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '82. The larger the flat is, ______ my family feel.',
                  'opts': ['the comfortable', 'the more comfortable', 'the most comfortable', 'the comfortabler'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '83. I try to ______ my goal of cycling five kilometres a day.',
                  'opts': ['accomplish', 'get', 'delay', 'preserve'],
                  'ans': 0},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '84. There is a sense of ______ in our neighbourhood; we care for and help each other.',
                  'opts': ['humour', 'community', 'responsibility', 'duty'],
                  'ans': 1},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '85. Ho Chi Minh City is a ______ city. It is always full of activities.',
                  'opts': ['slow', 'concrete', 'bored', 'bustling'],
                  'ans': 3},
                 {'part': 'I. Language Focus',
                  'section': 'Vocabulary & Grammar – Choose the best answer',
                  'q': '86. Many people ______ with the flu in the winter.',
                  'opts': ['come down', 'pass down', 'cut down', 'get around'],
                  'ans': 0},
                 {'part': 'II. Reading',
                  'section': 'Task 1. Visiting a Traditional Conical Hat Village',
                  'passage': 'Last weekend, our class took a field trip to Chuong Village, a famous traditional **(1) ______** in Ha Noi. '
                             'This place is well-known across the country for making conical hats (nón lá). When we arrived, we spent an '
                             'hour walking and **(2) ______** the village to see how local people live and work.\n'
                             '\n'
                             'We visited the workshop of Mr. Nam, a skilled **(3) ______** who has made conical hats for over forty years. '
                             'He explained that making a good hat requires patience and careful steps, from selecting palm leaves to '
                             'sewing them onto bamboo frames. He also told us that this traditional skill has been **(4) ______** from '
                             'generation to generation in his family. Before leaving, we bought some mini conical hats as souvenirs and '
                             'tasted a local **(5) ______** at a small stall near the village gate. It was truly a memorable experience '
                             'for all of us.',
                  'q': 'Blank (1): ...a famous traditional (1) ______ in Ha Noi.',
                  'opts': ['craft village', 'tourist attraction', 'shopping mall', 'community centre'],
                  'ans': 0},
                 {'part': 'II. Reading',
                  'section': 'Task 1. Visiting a Traditional Conical Hat Village',
                  'q': 'Blank (2): ...spent an hour walking and (2) ______ the village to see how local people live and work.',
                  'opts': ['looking after', 'looking around', 'looking for', 'looking up'],
                  'ans': 1},
                 {'part': 'II. Reading',
                  'section': 'Task 1. Visiting a Traditional Conical Hat Village',
                  'q': 'Blank (3): ...Mr. Nam, a skilled (3) ______ who has made conical hats for over forty years.',
                  'opts': ['firefighter', 'electrician', 'artisan', 'collector'],
                  'ans': 2},
                 {'part': 'II. Reading',
                  'section': 'Task 1. Visiting a Traditional Conical Hat Village',
                  'q': 'Blank (4): ...this traditional skill has been (4) ______ from generation to generation in his family.',
                  'opts': ['passed down', 'cut down', 'turned down', 'broken down'],
                  'ans': 0},
                 {'part': 'II. Reading',
                  'section': 'Task 1. Visiting a Traditional Conical Hat Village',
                  'q': 'Blank (5): ...and tasted a local (5) ______ at a small stall near the village gate.',
                  'opts': ['facility', 'suburb', 'property', 'specialty'],
                  'ans': 3},
                 {'part': 'II. Reading',
                  'section': 'Task 2. Living in a Modern Metropolis',
                  'passage': 'Big cities around the world are becoming more bustling and crowded every year as millions of people move '
                             'there for better job opportunities and higher education. Living in a modern metropolis offers many exciting '
                             'benefits. Residents can easily access top-quality healthcare, modern shopping malls, and diverse '
                             'entertainment centres. In addition, well-developed public amenities such as parks, libraries, and sports '
                             "complexes help improve people's daily lives.\n"
                             '\n'
                             'However, rapid urbanization also brings several serious drawbacks. During rush hours, traffic congestion '
                             'becomes a major headache for commuters, wasting both time and fuel. Furthermore, exhaust fumes from millions '
                             'of motorbikes and cars, along with dust from construction sites, lead to severe air pollution. Some people '
                             'even describe big cities as a "concrete jungle" because green spaces are shrinking. To make cities more '
                             'liveable, local authorities are encouraging residents to use public transport like the metro and electric '
                             'buses instead of private vehicles.',
                  'q': '1. Why do millions of people move to big cities every year?',
                  'opts': ['To enjoy peaceful green spaces',
                           'To find better jobs and higher education',
                           'To avoid using public transport',
                           'To build modern shopping malls'],
                  'ans': 1},
                 {'part': 'II. Reading',
                  'section': 'Task 2. Living in a Modern Metropolis',
                  'q': '2. Which of the following is NOT mentioned as a public amenity in the passage?',
                  'opts': ['Parks', 'Libraries', 'Museums', 'Sports complexes'],
                  'ans': 2},
                 {'part': 'II. Reading',
                  'section': 'Task 2. Living in a Modern Metropolis',
                  'q': '3. What happens during rush hours in a modern metropolis?',
                  'opts': ['Public transport becomes completely free.',
                           'People spend less time commuting to work.',
                           'Traffic jams cause a waste of time and fuel.',
                           'Construction sites stop working to reduce dust.'],
                  'ans': 2},
                 {'part': 'II. Reading',
                  'section': 'Task 2. Living in a Modern Metropolis',
                  'q': '4. Why do some people call big cities a "concrete jungle"?',
                  'opts': ['Because there are fewer green spaces left.',
                           'Because there are too many trees in parks.',
                           'Because the air is cleaner than in the countryside.',
                           'Because people prefer living in wooden houses.'],
                  'ans': 0},
                 {'part': 'II. Reading',
                  'section': 'Task 2. Living in a Modern Metropolis',
                  'q': '5. What are local authorities doing to make cities more liveable?',
                  'opts': ['Banning all construction sites in the city centre',
                           'Building more private cars and motorbikes',
                           'Closing down entertainment centres during rush hours',
                           'Encouraging people to use public transport'],
                  'ans': 3},
                 {'part': 'II. Reading',
                  'section': 'Task 3. How Teens Can Maintain a Well-Balanced Life (True / False)',
                  'passage': 'Secondary school students often face a lot of pressure from homework, exams, and expectations from parents. '
                             'Because of this, many teenagers feel stressed out and forget to take care of themselves. To maintain a '
                             'well-balanced life, teens need to look after both their physical and mental health.\n'
                             '\n'
                             'First, eating a healthy diet and getting enough sleep are essential. Teens should avoid junk food and sugary '
                             'drinks, and try to sleep at least eight hours every night. Doing regular exercise, such as cycling, '
                             'swimming, or playing badminton, also helps boost energy and improve mood. Second, students must learn how to '
                             'manage their time effectively. Making a daily to-do list and giving priority to the most urgent tasks can '
                             'prevent them from staying up too late. Finally, spending time chatting with friends or pursuing a hobby is a '
                             'great way to relax after hard school days.',
                  'q': '1. Homework and exams are among the reasons why teenagers feel stressed.',
                  'opts': ['True (T)', 'False (F)'],
                  'ans': 0},
                 {'part': 'II. Reading',
                  'section': 'Task 3. How Teens Can Maintain a Well-Balanced Life (True / False)',
                  'q': '2. Physical health is more important than mental health for a balanced life.',
                  'opts': ['True (T)', 'False (F)'],
                  'ans': 1},
                 {'part': 'II. Reading',
                  'section': 'Task 3. How Teens Can Maintain a Well-Balanced Life (True / False)',
                  'q': '3. Teenagers are advised to sleep eight hours or more each night.',
                  'opts': ['True (T)', 'False (F)'],
                  'ans': 0},
                 {'part': 'II. Reading',
                  'section': 'Task 3. How Teens Can Maintain a Well-Balanced Life (True / False)',
                  'q': '4. Making a daily to-do list makes students stay up later to finish their work.',
                  'opts': ['True (T)', 'False (F)'],
                  'ans': 1},
                 {'part': 'II. Reading',
                  'section': 'Task 3. How Teens Can Maintain a Well-Balanced Life (True / False)',
                  'q': '5. Talking with friends can help teens reduce stress after studying.',
                  'opts': ['True (T)', 'False (F)'],
                  'ans': 0},
                 {'part': 'II. Reading',
                  'section': 'Task 5. Weekend Experience Programs for Teens (A, B, or C)',
                  'passage': '**A. Eco-Tour in Cuc Phuong National Park:** This program offers an exhilarating trip into nature. You will '
                             'go trekking through the forest and learn about rare flora and fauna from experienced forest rangers. You '
                             'will also have a chance to help protect the environment by planting young trees and cleaning up the '
                             'campsite.\n'
                             '\n'
                             '**B. Bat Trang Pottery Village Workshop:** Our workshop gives you a hands-on experience with traditional '
                             'handicrafts. Skilled local artisans will show you how to shape clay and paint patterns on vases. You will '
                             'practise making your own pottery products, and you can take your favourite piece home as a souvenir at the '
                             'end of the day.\n'
                             '\n'
                             '**C. Junior Soldiers Summer Camp:** This camp is designed to build confidence and independence. Under the '
                             'guidance of experienced military instructors, teens will join exciting team-building games and basic '
                             'physical training. You will also learn essential survival skills, such as putting up a tent and cooking '
                             'simple meals outdoors.',
                  'q': '1. Teens can learn directly from experienced experts or skilled people.',
                  'opts': ['A', 'B', 'C'],
                  'ans': 1},
                 {'part': 'II. Reading',
                  'section': 'Task 5. Weekend Experience Programs for Teens (A, B, or C)',
                  'q': '2. Participants have a chance to make a product by themselves.',
                  'opts': ['A', 'B', 'C'],
                  'ans': 1},
                 {'part': 'II. Reading',
                  'section': 'Task 5. Weekend Experience Programs for Teens (A, B, or C)',
                  'q': '3. It helps teens explore and protect the natural environment.',
                  'opts': ['A', 'B', 'C'],
                  'ans': 0},
                 {'part': 'II. Reading',
                  'section': 'Task 5. Weekend Experience Programs for Teens (A, B, or C)',
                  'q': '4. Teens will take part in outdoor physical activities or games.',
                  'opts': ['A', 'B', 'C'],
                  'ans': 2},
                 {'part': 'II. Reading',
                  'section': 'Task 5. Weekend Experience Programs for Teens (A, B, or C)',
                  'q': '5. Students can keep an item they create during the trip.',
                  'opts': ['A', 'B', 'C'],
                  'ans': 1}],
         'written': [{'part': 'II. Reading',
                      'section': 'Task 4. Life in a Traditional Vietnamese Village (NO MORE THAN FOUR WORDS)',
                      'prompt': '1. What were the roofs of traditional village houses made of?',
                      'answers': ['thatched roofs', 'thatch', 'they were made of thatch']},
                     {'part': 'II. Reading',
                      'section': 'Task 4. Life in a Traditional Vietnamese Village (NO MORE THAN FOUR WORDS)',
                      'prompt': '2. Besides worshipping, what else did villagers use the communal house for?',
                      'answers': ['gathering spot',
                                  'discussing matters and celebrating festivals',
                                  'discuss matters, celebrate festivals']},
                     {'part': 'II. Reading',
                      'section': 'Task 4. Life in a Traditional Vietnamese Village (NO MORE THAN FOUR WORDS)',
                      'prompt': '3. How many generations often lived together in an extended family?',
                      'answers': ['three or four generations', 'three or four']},
                     {'part': 'II. Reading',
                      'section': 'Task 4. Life in a Traditional Vietnamese Village (NO MORE THAN FOUR WORDS)',
                      'prompt': '4. Where did children use to fly kites in the past?',
                      'answers': ['in the open fields', 'open fields']},
                     {'part': 'II. Reading',
                      'section': 'Task 4. Life in a Traditional Vietnamese Village (NO MORE THAN FOUR WORDS)',
                      'prompt': '5. What are local communities trying to do with ancient traditions today?',
                      'answers': ['preserve and pass down', 'preserve these ancient traditions']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '1. I have little time to chat with my friends every day. (WISH) → I ',
                      'answers': ['I wish I had more time to chat with my friends every day.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "2. In the past the villagers didn't live as happily as they do now. (MORE) → The villagers now ",
                      'answers': ['The villagers now live more happily than they did in the past.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "3. I don't know how I can cook the local speciality. (TO) → I don't know ",
                      'answers': ["I don't know how to cook the local speciality."]},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '4. The winter gets close. It becomes dark. (DARKER) → The ',
                      'answers': ['The closer the winter gets, the darker it becomes.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '5. His accountant advised him to stop doing his business. (DOWN) → His accountant advised him ',
                      'answers': ['His accountant advised him to close down his business.',
                                  'His accountant advised him to cut down on his business.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "6. That house is part of the town's heritage, but the council is demolishing it. (WISH) → I ",
                      'answers': ["I wish the council weren't demolishing that house.",
                                  "I wish the council wasn't demolishing that house."]},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '7. Your village does not have access to clean piped water. (WISH) → I ',
                      'answers': ['I wish my village had access to clean piped water.',
                                  'I wish our village had access to clean piped water.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '8. She and her classmates have a friendly relationship. (GET ON WITH) → She ',
                      'answers': ['She gets on well with her classmates.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '9. In order to have a good relationship with my new friend, I often talk to him. (GET ON WITH) → In order '
                                'to ',
                      'answers': ['In order to get on well with my new friend, I often talk to him.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "10. He doesn't know how to swim. (KNEW) → He wishes ",
                      'answers': ['He wishes he knew how to swim.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "11. I don't have enough money to travel to Sydney. (HAD) → I wish ",
                      'answers': ['I wish I had enough money to travel to Sydney.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "12. When we aren't at home, our neighbours are responsible for our cats. (TAKE CARE OF) → When we aren't ",
                      'answers': ["When we aren't at home, our neighbours take care of our cats."]},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "13. I'm sorry that I don't have time to attend your event tomorrow. (WISH) → I ",
                      'answers': ['I wish I had time to attend your event tomorrow.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "14. It's a pity that we do not have a long summer holiday. (HAD) → I wish ",
                      'answers': ['I wish we had a long summer holiday.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "15. Tell me the whole truth or I won't help you. (DON'T) → If ",
                      'answers': ["If you don't tell me the whole truth, I won't help you."]},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '16. Before we go to a new place, we always get information about it. (FIND OUT) → Before ',
                      'answers': ['Before we go to a new place, we always find out information about it.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '17. They are wondering where they can buy traditional handicrafts. (TO) → They are wondering ',
                      'answers': ['They are wondering where to buy traditional handicrafts.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '18. There is no organisation for social activities for teenagers in your town. → I wish ',
                      'answers': ['I wish there were an organisation for social activities for teenagers in my town.',
                                  'I wish there was an organisation for social activities for teenagers in my town.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': "19. I'm sorry that I don't live near my office. → I wish ",
                      'answers': ['I wish I lived near my office.']},
                     {'part': 'III. Writing',
                      'section': 'Task 1. Rewrite each of the sentences as suggested',
                      'prompt': '20. As people get older, they seem to travel less. → The older ',
                      'answers': ['The older people get, the less they seem to travel.']}]},
 'TP': {'label': 'TP – Thành Phước (Revision 1, 2, 3)',
        'parts': ['Tất cả (Full đề)', 'Revision 1 (Thành Phước)', 'Revision 2 (Thành Phước)', 'Revision 3 (Thành Phước)'],
        'mcq': [{'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '1. The school managers give ______________ to improving education quality. They consider it more important than '
                      'anything else.',
                 'opts': ['priority', 'help', 'support', 'way'],
                 'ans': 0},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': "2. There is a big ______________ site near my house, so it's very noisy.",
                 'opts': ['construction', 'construct', 'constructing', 'constructed'],
                 'ans': 0},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '3. The facilities which are available to everybody in an area like parks, schools, shopping centres, etc. are '
                      'public ______________.',
                 'opts': ['offices', 'features', 'amenities', 'services'],
                 'ans': 2},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '4. The garbage ______________ comes every Friday to pick up our trash.',
                 'opts': ['worker', 'collector', 'officer', 'assistant'],
                 'ans': 1},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '5. When the teacher asked him a question, his mind suddenly ______________.',
                 'opts': ['went blank', 'became exhausted', 'went empty', 'took an excursion'],
                 'ans': 0},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '6. I wish he ______________ complaining about his parents and had a heart-to-heart conversation with them.',
                 'opts': ['will stop', 'stops', 'has stopped', 'stopped'],
                 'ans': 3},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '7. He ______________ in this company for five years.',
                 'opts': ['worked', 'has worked', 'have worked', 'is working'],
                 'ans': 1},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '8. Nam ______________ his mother since he left home.',
                 'opts': ["doesn't meet", "hasn't met", "didn't meet", "haven't met"],
                 'ans': 1},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': "9. My sister and I ______________ a movie about Vietnamese traditions at 9 o'clock last night.",
                 'opts': ['watched', 'were watching', 'watch', 'are watching'],
                 'ans': 1},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': "10. They don't know ______________ to improve the facilities of the local swimming pool.",
                 'opts': ['where', 'what', 'why', 'how'],
                 'ans': 3},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '11. If you want to stay healthy, you ______________ eat too much junk food.',
                 'opts': ['should', "shouldn't", 'will', "can't"],
                 'ans': 1},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '12. They are wondering ______________ to buy traditional handicrafts.',
                 'opts': ['what', 'where', 'who', 'if'],
                 'ans': 1},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '13. She often ______________ with her friends on Sunday.',
                 'opts': ['runs out of', 'looks after', 'hangs out', 'cuts on'],
                 'ans': 2},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '14. Choose the correct option (A, B, C, or D) to indicate the word which is stressed differently from that the '
                      'rest.',
                 'opts': ['deadline', 'fragrance', 'delay', 'campus'],
                 'ans': 2},
                {'part': 'Revision 1 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '15. Choose the correct option (A, B, C, or D) to indicate the word whose underlined part is pronounced differently '
                      'from the others.',
                 'opts': ['standard', 'natural', 'factor', 'ancient'],
                 'ans': 3},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': "1. His grandparents don't believe in a(n) ______________ parent-child relationship.",
                 'opts': ['personal', 'interesting', 'democratic', 'extended'],
                 'ans': 2},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '2. Mr Tan lives in the ______________, but he works in the city centre, so it takes him 30 minutes to go to work.',
                 'opts': ['suburbs', 'downtown', 'buildings', 'small house'],
                 'ans': 0},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '3. The city center is always ______________ with people during rush hour.',
                 'opts': ['bustling', 'special', 'empty', 'quiet'],
                 'ans': 0},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '4. This building is no longer ______________; nobody lives in it.',
                 'opts': ['historical', 'located', 'magnificent', 'occupied'],
                 'ans': 3},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '5. If his father ______________ proper medical care, he might recover from his operation.',
                 'opts': ['get', 'gets', 'will get', 'got'],
                 'ans': 1},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '6. Mai ______________ a video last night when I called her.',
                 'opts': ['was watching', 'watched', 'is watching', 'watches'],
                 'ans': 0},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': "7. I wish we ______________ to a bigger house. I don't have my own room.",
                 'opts': ['will move', 'moving', "won't move", 'moved'],
                 'ans': 3},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '8. The more exercise you do, the ______________ you may become.',
                 'opts': ['healthy', 'healthier', 'healthiest', 'healthily'],
                 'ans': 1},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '9. We ______________ this traditional festival several times.',
                 'opts': ['visited', 'have visited', 'visit', 'are visiting'],
                 'ans': 1},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '10. The traditional recipe for our famous apple pie has been ______________ through generations in our family.',
                 'opts': ['handed down', 'passed on', 'given out', 'broken down'],
                 'ans': 0},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '11. I wish I ______________ how to play the guitar.',
                 'opts': ['know', 'knew', 'will know', 'am knowing'],
                 'ans': 1},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '12. We have run ______________ sugar, so I need to buy some at the supermarket.',
                 'opts': ['out of', 'up', 'away', 'into'],
                 'ans': 0},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '13. Lan: "Do you mind lending me your bike?" – Tuan: "______________"',
                 'opts': ['No, thanks.', "Yes, I'd love to.", 'Yes, I do.', 'Not at all.'],
                 'ans': 3},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '14. Choose the correct option (A, B, C, or D) to indicate the word which is stressed differently from that the '
                      'rest.',
                 'opts': ['promote', 'structure', 'observe', 'preserve'],
                 'ans': 1},
                {'part': 'Revision 2 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '15. Choose the correct option (A, B, C, or D) to indicate the word whose underlined part is pronounced differently '
                      'from the others.',
                 'opts': ['community', 'firefighter', 'anxiety', 'assignment'],
                 'ans': 1},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': "1. There are too many ______________ in this classroom it's hard for me to pay attention to the lesson.",
                 'opts': ['difficulties', 'distractions', 'obstacles', 'omissions'],
                 'ans': 1},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '2. Tom wishes he ______________ an eco-tour to Cuc Phuong National Park someday.',
                 'opts': ['takes', 'took', 'would take', 'will take'],
                 'ans': 2},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '3. If teenagers ______________ a balanced diet, they will have more energy for their daily activities.',
                 'opts': ['eats', 'will eat', 'ate', 'eat'],
                 'ans': 3},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '4. Bun nuoc leo is a famous ______________ of Khmer people.',
                 'opts': ['special', 'speciality', 'specialize', 'specially'],
                 'ans': 1},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '5. We are encouraging the people in our community to cut ______________ on plastic bags.',
                 'opts': ['out', 'up', 'down', 'back'],
                 'ans': 2},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '6. The room is rather noisy. I wish it ______________ quieter so I could concentrate.',
                 'opts': ['is', 'will be', 'has been', 'were'],
                 'ans': 3},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '7. It is important to ______________ your homework and look for mistakes carefully.',
                 'opts': ['get over', 'go over', 'come over', 'turn over'],
                 'ans': 1},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '8. Sarah ______________ a book while her brother was doing his homework.',
                 'opts': ['was reading', 'is reading', 'reads', 'will read'],
                 'ans': 0},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '9. Hoa was not sure when ______________ the news to him.',
                 'opts': ['break', 'broken', 'to break', 'breaking'],
                 'ans': 2},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '10. The later it gets at night, the ______________ it becomes.',
                 'opts': ['cold', 'more cold', 'colder', 'coldest'],
                 'ans': 2},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '11. Children nowadays have more freedom to ______________ their interests.',
                 'opts': ['pay for', 'replace', 'know', 'pursue'],
                 'ans': 3},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '12. Emily ______________ many new recipes from her grandmother lately.',
                 'opts': ['learns', 'was learning', 'has learnt', 'learnt'],
                 'ans': 2},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '13. Minh: "I can lend you this book if you are interested in reading it." – Peter: "______________"',
                 'opts': ['You did a great job!',
                          'Thanks. I prefer going by bus.',
                          "I didn't know you like reading books.",
                          "Thanks. I'll take good care of it."],
                 'ans': 3},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C or D)',
                 'q': '14. Choose the correct option (A, B, C, or D) to indicate the word whose underlined part is pronounced differently '
                      'from the others.',
                 'opts': ['artisan', 'accomplish', 'fattening', 'handicraft'],
                 'ans': 0},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'I. Choose the best option (A, B, C, or D)',
                 'q': '15. Choose the correct option (A, B, C, or D) to indicate the word which is stressed differently from that the '
                      'rest.',
                 'opts': ['brilliant', 'religious', 'dependent', 'extended'],
                 'ans': 0},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'IV. Read parts of the notices about different workshops for teens (A, B, or C)',
                 'passage': "**A.** This workshop focuses on designing posters on Canva. You'll use your new skills to make a poster with "
                            "any themes you like on Canva. We've got a lot of sample posters and poster templates to give you ideas. "
                            "You'll have a chance to work with our experienced instructors and to present your poster at the end, too.\n"
                            '\n'
                            "**B.** Our workshop is all about dealing with problems teens face in their daily life. You'll have a chance "
                            "to talk about your own problems, and our counsellors will help you solve them. We'll also share with you tips "
                            'on time management, priority setting, and how to live a healthy life.\n'
                            '\n'
                            "**C.** This workshop shows you how to choose good ingredients and cook healthy dishes. You'll have a chance "
                            "to practise choosing and buying meat and vegetables in a nearby supermarket. You'll also be able to cook some "
                            'dishes at the workshop. Our professional cooks will give you feedback to improve your cooking.',
                 'q': '1. Teens will practise doing things, using the new skills.',
                 'opts': ['A', 'B', 'C'],
                 'ans': 0},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'IV. Read parts of the notices about different workshops for teens (A, B, or C)',
                 'q': '2. Teens can work with professional people.',
                 'opts': ['A', 'B', 'C'],
                 'ans': 2},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'IV. Read parts of the notices about different workshops for teens (A, B, or C)',
                 'q': "3. It deals with teens' daily problems.",
                 'opts': ['A', 'B', 'C'],
                 'ans': 1},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'IV. Read parts of the notices about different workshops for teens (A, B, or C)',
                 'q': '4. Teens can improve their skills based on the feedback from professionals.',
                 'opts': ['A', 'B', 'C'],
                 'ans': 2},
                {'part': 'Revision 3 (Thành Phước)',
                 'section': 'IV. Read parts of the notices about different workshops for teens (A, B, or C)',
                 'q': '5. Teens will present their product.',
                 'opts': ['A', 'B', 'C'],
                 'ans': 0}],
        'written': [{'part': 'Revision 1 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': "1. I don't have enough money to travel to famous destinations. (Wish) → I wish ",
                     'answers': ['I wish I had enough money to travel to famous destinations.']},
                    {'part': 'Revision 1 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': '2. The city is crowded. It is difficult to find a parking space. (The more) → The more ',
                     'answers': ['The more crowded the city is, the more difficult it is to find a parking space.']},
                    {'part': 'Revision 1 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': "3. I don't know how I can cook the local speciality. (To) → I don't know ",
                     'answers': ["I don't know how to cook the local speciality."]},
                    {'part': 'Revision 1 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': "4. The last time Hoa visited her hometown was five years ago. (For) → Hoa hasn't ",
                     'answers': ["Hoa hasn't visited her hometown for five years."]},
                    {'part': 'Revision 1 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': "5. It will be impossible to develop if we don't apply new technologies. (Unless) → Unless we ",
                     'answers': ['Unless we apply new technologies, it will be impossible to develop.']},
                    {'part': 'Revision 1 (Thành Phước)',
                     'section': 'III. Arrange the following sentences into a meaningful conversation',
                     'prompt': "A. Brian: Not yet, but I've heard great things about it! People say it's really fast.\n"
                               "B. Ally: You definitely should. It's a game-changer for getting around the city.\n"
                               'C. Ally: Have you had a chance to try the new sky train yet?\n'
                               'D. Ally: It is! I used it yesterday, and it cut my commute time in half.\n'
                               "E. Brian: That's amazing. I'm looking forward to giving it a try soon.",
                     'answers': ['C - A - D - B - E', 'CADBE', 'C, A, D, B, E']},
                    {'part': 'Revision 2 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': "1. I want to speak English fluently, but I can't. (Wish) → I wish ",
                     'answers': ['I wish I could speak English fluently.']},
                    {'part': 'Revision 2 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': '2. The volunteers ask how they can help the community. (To) → The volunteer ask ',
                     'answers': ['The volunteers ask how to help the community.', 'The volunteer ask how to help the community.']},
                    {'part': 'Revision 2 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': '3. Do regular exercise and you may have good sleep. (If) → If you ',
                     'answers': ['If you do regular exercise, you may have good sleep.']},
                    {'part': 'Revision 2 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': "4. I think I'm getting a cold because of the unpredictable weather. (Come) → I think I'm ",
                     'answers': ["I think I'm coming down with a cold because of the unpredictable weather."]},
                    {'part': 'Revision 2 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': '5. The winter gets close. It becomes dark. (Darker) → The ',
                     'answers': ['The closer the winter gets, the darker it becomes.']},
                    {'part': 'Revision 2 (Thành Phước)',
                     'section': 'III. Arrange the following sentences into a meaningful conversation',
                     'prompt': "A. Brian: Not yet, but I've heard great things about it! People say it's really fast.\n"
                               "B. Ally: You definitely should. It's a game-changer for getting around the city.\n"
                               'C. Ally: Have you had a chance to try the new sky train yet?\n'
                               'D. Ally: It is! I used it yesterday, and it cut my commute time in half.\n'
                               "E. Brian: That's amazing. I'm looking forward to giving it a try soon.",
                     'answers': ['C - A - D - B - E', 'CADBE', 'C, A, D, B, E']},
                    {'part': 'Revision 3 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': '1. Mrs Mai becomes older, she feels forgetful. (The older) → The older ',
                     'answers': ['The older Mrs Mai becomes, the more forgetful she feels.']},
                    {'part': 'Revision 3 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': "2. My mother isn't here to take me home. (Wish) → I wish ",
                     'answers': ['I wish my mother were here to take me home.', 'I wish my mother was here to take me home.']},
                    {'part': 'Revision 3 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': '3. Lan started to live in Nha Trang 4 years ago. (Has) → Lan has ',
                     'answers': ['Lan has lived in Nha Trang for 4 years.', 'Lan has been living in Nha Trang for 4 years.']},
                    {'part': 'Revision 3 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': "4. We should leave right now or we won't get there in time. (DON'T) → If we ",
                     'answers': ["If we don't leave right now, we won't get there in time."]},
                    {'part': 'Revision 3 (Thành Phước)',
                     'section': 'II. Rewrite each of the two sentences as suggested',
                     'prompt': '5. My grandparents gave the skills to my parents. (Hand down) → My grandparents ',
                     'answers': ['My grandparents handed down the skills to my parents.']},
                    {'part': 'Revision 3 (Thành Phước)',
                     'section': 'III. Arrange the following sentences into a meaningful conversation',
                     'prompt': "A. Brian: I bet! It's important to remember the past.\n"
                               'B. Ally: My grandma showed me some old photos today.\n'
                               'C. Ally: I agree. It helps us understand where we come from.\n'
                               "D. Brian: Oh, that's nice. What were they about?\n"
                               'E. Ally: They were from her childhood. Life looked so different back then.',
                     'answers': ['B - D - E - A - C', 'BDEAC', 'B, D, E, A, C']}]}}

HEADERS = [
    "timestamp_vietnam", "attempt_id", "student_name", "class_name",
    "mcq_correct", "mcq_total", "written_correct", "written_total",
    "total_correct", "total_questions", "percent", "mcq_answers_json",
    "written_answers_json", "review_flags"
]

def normalize_answer(value):
    value = unicodedata.normalize("NFKC", value or "").lower().strip()
    value = value.replace("’", "'")
    value = re.sub(r"[.!?;,]+", "", value)
    value = re.sub(r"\s+", " ", value)
    return value

def save_to_supabase(record):
    """Save one attempt to Supabase when its URL and key are configured."""
    if "SUPABASE_URL" not in st.secrets or "SUPABASE_KEY" not in st.secrets:
        return False, "Supabase chưa được cấu hình trong Streamlit Secrets."

    from supabase import create_client

    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    client = create_client(url, key)
    client.table("english7_results").insert(record).execute()
    return True, "Supabase"

def save_local_csv(record):
    path = "ket_qua_english7.csv"
    new_df = pd.DataFrame([record])
    if os.path.exists(path):
        try:
            old_df = pd.read_csv(path)
            pd.concat([old_df, new_df], ignore_index=True).to_csv(path, index=False, encoding="utf-8-sig")
        except Exception:
            new_df.to_csv(path, index=False, encoding="utf-8-sig")
    else:
        new_df.to_csv(path, index=False, encoding="utf-8-sig")

st.title("📘 ENGLISH 9 – REVISION TEST (LTT & TP)")
st.write("Kiểm tra & ôn tập học kì 1 Tiếng Anh 9 (Lý Thái Tổ & Thành Phước) • Chấm điểm tự động • Lưu từng lượt làm")

with st.sidebar:
    st.header("Thông tin học sinh")
    student_name = st.text_input("Họ và tên", placeholder="Nhập họ tên")
    class_name = st.text_input("Lớp", placeholder="Ví dụ: 9/1")
    st.divider()
    st.subheader("Chọn đề kiểm tra (LTT hay TP)")
    selected_set = st.radio(
        "Chọn bộ đề:",
        options=["LTT", "TP"],
        format_func=lambda k: QUESTION_BANKS[k]["label"],
        index=0,
    )
    bank = QUESTION_BANKS[selected_set]
    selected_part = st.selectbox("Phạm vi làm bài:", bank["parts"], index=0)
    st.divider()
    st.caption("Em có thể làm bài nhiều lần. Mỗi lần nộp sẽ được ghi thành một lượt riêng.")

filtered_mcq = [q for q in bank["mcq"] if selected_part == "Tất cả (Full đề)" or q["part"] == selected_part]
filtered_written = [q for q in bank["written"] if selected_part == "Tất cả (Full đề)" or q["part"] == selected_part]

st.info(
    f"Bộ đề đang chọn: **{bank['label']}** · Phạm vi: **{selected_part}** — "
    f"Gồm **{len(filtered_mcq)} câu trắc nghiệm** và **{len(filtered_written)} câu tự luận / điền / sắp xếp**. "
    "Hãy đọc kỹ câu hỏi trước khi nộp bài."
)

form_key = f"english9_test_{selected_set}_{selected_part}"
with st.form(form_key, clear_on_submit=False):
    st.header("PHẦN A – TRẮC NGHIỆM & ĐỌC HIỂU")
    st.caption("Mỗi câu đúng được 1 điểm. Chưa chọn đáp án thì câu đó được tính 0 điểm.")
    mcq_responses = {}
    current_part = None
    current_section = None
    for i, item in enumerate(filtered_mcq):
        if item["part"] != current_part:
            current_part = item["part"]
            st.subheader(current_part)
            current_section = None
        if item["section"] != current_section:
            current_section = item["section"]
            st.markdown(f"**{current_section}**")
        if "passage" in item:
            st.info(item["passage"])
        labels = ["A", "B", "C", "D"][:len(item["opts"])]
        choices = [f"{labels[j]}. {opt}" for j, opt in enumerate(item["opts"])]
        mcq_responses[str(i + 1)] = st.radio(
            f"Câu {i + 1}. {item['q']}",
            choices,
            index=None,
            key=f"mcq_{selected_set}_{selected_part}_{i}",
            label_visibility="visible",
        )

    st.divider()
    st.header("PHẦN B – VIẾT LẠI CÂU / TRẢ LỜI NGẮN / SẮP XẾP HỘI THOẠI")
    st.caption("Mỗi câu khớp với đáp án mẫu được 1 điểm. Câu diễn đạt tương đương hoặc sắp xếp hội thoại có thể cần giáo viên xem lại.")
    written_responses = {}
    current_part = None
    current_section = None
    for i, item in enumerate(filtered_written):
        if item["part"] != current_part:
            current_part = item["part"]
            st.subheader(current_part)
            current_section = None
        if item["section"] != current_section:
            current_section = item["section"]
            st.markdown(f"**{current_section}**")
        st.markdown(f"**Câu {i + 1}.**")
        st.text(item["prompt"])
        written_responses[str(i + 1)] = st.text_input(
            "Nhập câu trả lời",
            key=f"written_{selected_set}_{selected_part}_{i}",
            placeholder="Ví dụ: I wish I had... hoặc C - A - D - B - E",
        )

    submitted = st.form_submit_button("NỘP BÀI VÀ CHẤM ĐIỂM", type="primary", use_container_width=True)

if submitted:
    if not student_name.strip() or not class_name.strip():
        st.error("Em cần nhập họ tên và lớp ở thanh bên trước khi nộp bài. Các câu trả lời vẫn còn trên màn hình; hãy nhập thông tin rồi nộp lại.")
    else:
        mcq_score = 0
        mcq_review = []
        for i, item in enumerate(filtered_mcq):
            selected = mcq_responses.get(str(i + 1))
            labels = ["A", "B", "C", "D"][:len(item["opts"])]
            correct_label = labels[item["ans"]]
            correct_text = f"{correct_label}. {item['opts'][item['ans']]}"
            is_correct = selected == correct_text
            mcq_score += int(is_correct)
            mcq_review.append({
                "number": i + 1,
                "part": item["part"],
                "question": item["q"],
                "selected": selected or "Chưa trả lời",
                "correct": correct_text,
                "is_correct": is_correct,
            })

        written_score = 0
        written_review = []
        for i, item in enumerate(filtered_written):
            response = written_responses.get(str(i + 1), "")
            accepted = {normalize_answer(a) for a in item["answers"]}
            is_correct = normalize_answer(response) in accepted
            written_score += int(is_correct)
            written_review.append({
                "number": i + 1,
                "part": item["part"],
                "prompt": item["prompt"],
                "response": response,
                "accepted": item["answers"][0],
                "is_correct": is_correct,
            })

        total_correct = mcq_score + written_score
        total_questions = len(filtered_mcq) + len(filtered_written)
        percent = round(total_correct / total_questions * 100, 2) if total_questions else 0.0
        attempt_id = str(uuid.uuid4())[:8].upper()
        now = datetime.now(ZoneInfo("Asia/Ho_Chi_Minh")).strftime("%Y-%m-%d %H:%M:%S")
        review_flags = f"Bộ đề: {selected_set} | Phạm vi: {selected_part}"

        record = {
            "timestamp_vietnam": now,
            "attempt_id": attempt_id,
            "student_name": student_name.strip(),
            "class_name": class_name.strip(),
            "mcq_correct": mcq_score,
            "mcq_total": len(filtered_mcq),
            "written_correct": written_score,
            "written_total": len(filtered_written),
            "total_correct": total_correct,
            "total_questions": total_questions,
            "percent": percent,
            "mcq_answers_json": json.dumps(mcq_responses, ensure_ascii=False),
            "written_answers_json": json.dumps(written_responses, ensure_ascii=False),
            "review_flags": review_flags,
        }
        st.session_state["last_result"] = {
            "record": record,
            "mcq_review": mcq_review,
            "written_review": written_review,
        }

        saved_to_database = False
        database_message = ""
        try:
            saved_to_database, database_message = save_to_supabase(record)
        except Exception as exc:
            database_message = f"Không thể ghi vào cơ sở dữ liệu Supabase: {exc}"

        if saved_to_database:
            st.session_state["save_status"] = ("success", "Đã lưu lượt làm vào cơ sở dữ liệu trực tuyến.")
        else:
            try:
                save_local_csv(record)
                st.session_state["save_status"] = ("warning", f"{database_message} Đã lưu dự phòng vào tệp CSV của ứng dụng. Trên Streamlit Cloud, CSV không bảo đảm tồn tại sau khi ứng dụng khởi động lại.")
            except Exception as exc:
                st.session_state["save_status"] = ("error", f"{database_message} Đồng thời không lưu được CSV dự phòng: {exc}")

if "last_result" in st.session_state:
    result = st.session_state["last_result"]
    record = result["record"]
    st.divider()
    st.header("📊 KẾT QUẢ BÀI LÀM")
    c1, c2, c3 = st.columns(3)
    c1.metric("Trắc nghiệm & Đọc hiểu", f"{record['mcq_correct']}/{record['mcq_total']}")
    c2.metric("Tự luận / Viết / Sắp xếp", f"{record['written_correct']}/{record['written_total']}")
    c3.metric("Tổng điểm", f"{record['total_correct']}/{record['total_questions']}", f"{record['percent']}%")
    st.write(f"**Học sinh:** {record['student_name']}  ·  **Lớp:** {record['class_name']}")
    st.write(f"**Mã lượt làm:** {record['attempt_id']}  ·  **Thời gian:** {record['timestamp_vietnam']}  ·  **{record['review_flags']}**")
    status_kind, status_text = st.session_state.get("save_status", ("warning", "Chưa xác định trạng thái lưu."))
    if status_kind == "success":
        st.success(status_text)
    elif status_kind == "error":
        st.error(status_text)
    else:
        st.warning(status_text)

    with st.expander("Xem đáp án trắc nghiệm & đọc hiểu"):
        for item in result["mcq_review"]:
            symbol = "✅" if item["is_correct"] else "❌"
            st.markdown(f"{symbol} **[{item['part']}] Câu {item['number']}.** {item['question']}")
            st.write(f"Em chọn: {item['selected']}  |  Đáp án tham khảo: {item['correct']}")

    with st.expander("Xem đáp án phần viết lại câu / trả lời ngắn / sắp xếp"):
        for item in result["written_review"]:
            symbol = "✅" if item["is_correct"] else "❌"
            st.markdown(f"{symbol} **[{item['part']}] Câu {item['number']}.**")
            st.text(item["prompt"])
            st.write(f"Em trả lời: {item['response'] or 'Chưa trả lời'}")
            if not item["is_correct"]:
                st.write(f"Đáp án tham khảo: {item['accepted']}")

    st.caption("Muốn làm lại, em có thể chỉnh sửa câu trả lời phía trên rồi nhấn NỘP BÀI VÀ CHẤM ĐIỂM lần nữa. Mỗi lần nộp được lưu thành một lượt riêng.")

with st.expander("Hướng dẫn dành cho giáo viên: cấu hình cơ sở dữ liệu"):
    st.markdown("""
Ứng dụng lưu từng lượt làm vào bảng `english7_results` trên Supabase (kèm thông tin bộ đề `LTT` hay `TP` trong cột `review_flags`). Hãy kiểm tra và tinh chỉnh lại đáp án tham khảo cho phù hợp với ma trận đề của từng trường trước khi cho học sinh làm bài chính thức.
""")

st.caption("Ứng dụng kiểm tra ôn tập Tiếng Anh 9 dựa trên tracnghiem9-LTT.docx và tracnghiem9-TP.docx.")
