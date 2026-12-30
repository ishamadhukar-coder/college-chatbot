import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

questions = [
    "canteen",
    "what courses are available",
    "where is the college located",
    "when was the college established",
    "is the college government or private",
    "what is the college ranking",
    "is the college approved by AICTE",
    "does the college have NAAC accreditation",

    "what is the total college fees",
    "what is the BTech fees",
    "what is the CSE fees",
    "what is the hostel fees",
    "are scholarships available",
    "how to apply for admission",
    "what is the admission eligibility",
    "what entrance exams are accepted",
    "is direct admission available",
    "what is the admission process",

    "what is the highest package",
    "what is the average package",
    "what is the lowest package",
    "what is the placement percentage",
    "which company offers the highest package",
    "which companies visit the campus",
    "how many students get placed every year",
    "which branch has the best placement",
    "are internship opportunities available",
    "what is the CSE average package",
    "what is the CSE highest package",

    "what branches are available",
    "is computer science available",
    "is artificial intelligence available",
    "is data science available",
    "is mechanical engineering available",
    "is civil engineering available",
    "is electrical engineering available",
    "what is the duration of BTech",
    "how many seats are available in CSE",

    "is hostel available",
    "are AC rooms available in hostel",
    "is WiFi available on campus",
    "is library available",
    "are sports facilities available",
    "is transportation available",
    "is a medical facility available",
    "is cafeteria available",
    "are gym facilities available",

    "does the college organize technical fests",
    "are coding clubs available",
    "are hackathons organized",
    "are cultural events organized",
    "are industrial visits organized",

    "what is the college timing",
    "is attendance compulsory",
    "does the college provide internships",
    "is uniform compulsory",
    "is ragging prohibited",

    "which college is best for CSE",
    "which college has the highest placement",
    "which college has the lowest fees",
    "compare college fees and placements",
    "is this college worth joining"
]
answers = [
    # Basic College Information
    "Yes,available timing 9am to 9pm",
    "JUET offers BTech, BBA, Diploma, MTech, MSc and PhD courses.",
    "JUET is located in Raghogarh, Guna, Madhya Pradesh.",
    "JUET was established in 2010.",
    "JUET is a private university.",
    "JUET has national accreditation and recognition. Check its official website for current rankings.",
    "JUET is approved by the relevant regulatory authorities. Check the latest AICTE approval status for specific courses.",
    "JUET has NAAC A+ accreditation.",

    # Fees and Admission
    "The BTech academic fee for 2026-27 is approximately 2.42 lakh per year.",
    "The BTech academic fee is approximately 2.42 lakh per year for 2026-27.",
    "The CSE fee follows the applicable BTech fee structure.",
    "The hostel fee is 84,000 rupees per semester for Indian students.",
    "Yes, scholarship opportunities may be available. Contact the admission office for eligibility.",
    "You can apply through the official JUET admission website.",
    "Admission eligibility depends on the course and qualifying examination.",
    "Admission criteria may include JEE Main scores and other university-approved routes.",
    "Contact the admission department for direct admission eligibility.",
    "The admission process includes application, eligibility verification and counselling.",

    # Placement Information
    "The highest package reported for the 2026 graduating batch is 36 LPA.",
    "JUET publishes average packages for its top-performing student groups. The top 100 average for 2026 was 10 LPA.",
    "The lowest package is not officially specified in the published placement highlights.",
    "The absolute placement rate for the 2022-26 batch was 93%.",
    "The highest package company should be confirmed from the latest placement report.",
    "Recruiters include companies from IT, consulting and core engineering sectors.",
    "Placement statistics depend on the graduating batch.",
    "Placement opportunities vary by branch and student performance.",
    "Yes, students can explore internship opportunities through the university and external companies.",
    "The separate CSE average package is not specified in the published placement highlights.",
    "The CSE-specific highest package is not separately specified in the published placement highlights.",

    # Courses and Departments
    "JUET offers Chemical, Civil, Computer Science, Electronics, Mechanical and specialized CSE programs.",
    "Yes, Computer Science and Engineering is available.",
    "Yes, CSE Artificial Intelligence and Machine Learning is available.",
    "Yes, CSE Data Science is available.",
    "Yes, Mechanical Engineering is available.",
    "Yes, Civil Engineering is available.",
    "Yes, Electronics and Communication Engineering is available.",
    "The BTech course duration is four years.",
    "The CSE seat intake depends on the admission year. Contact the university for the current intake.",

    # Hostel and Campus Facilities
    "Yes, separate hostel facilities are available for boys and girls.",
    "Contact the hostel office for the latest AC room options and charges.",
    "Yes, internet connectivity is available on campus and in hostels.",
    "Yes, JUET has a Learning Resource Centre with books and digital resources.",
    "Yes, indoor and outdoor sports facilities are available.",
    "Transport facilities are available. Contact the university for routes and charges.",
    "Yes, a medical centre is available on campus.",
    "Yes, a cafeteria is available on campus.",
    "Yes, gym facilities are available in the hostels.",

    # Student Life
    "Yes, JUET organizes technical and other university events.",
    "Students can participate in technical and student clubs.",
    "Yes, students can participate in hackathons and technical activities.",
    "Yes, cultural events and university concerts are organized.",
    "Industrial exposure opportunities may be available through academic activities.",

    # General College Information
    "Contact the university administration for the latest college timings.",
    "Yes, students are expected to follow the university attendance requirements.",
    "Yes, students can explore internship opportunities.",
    "Check the current university dress code policy.",
    "Yes, ragging is strictly prohibited at JUET.",

    # College Comparison
    "JUET offers several engineering branches. The best option depends on your interests and placement goals.",
    "The highest package reported for the 2026 graduating batch is 36 LPA.",
    "JUET's BTech academic fee is approximately 2.42 lakh per year for 2026-27.",
    "JUET offers engineering courses with placement and campus facilities. Compare the latest official reports before deciding.",
    "JUET can be a good option depending on your preferred branch, budget, academic goals and placement expectations."
]
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(questions)


st.markdown("<h1 style='color: blue;'>Jaypee University of Engineering and Technology</h1>", unsafe_allow_html=True)
st.image("college.jpg", width=400)
st.write("College Chatbot")
st.sidebar.title("College Info")
st.sidebar.write("📍 Jaypee University")
st.sidebar.write("💰 Fees: 2 Lakh / year")
st.sidebar.write("🏠 Hostel: 80k / year")
st.sidebar.write("🕘 Timing: 9am - 4pm")
st.info("Try: what courses are available, where is the college located, how to apply for admission, is library available,what is the college timing,fees,Hostel,Admission")
questions = st.chat_input("Ask college chatbot")

if questions:
    with st.chat_message("user"):
        st.write(questions)

    user_q = vectorizer.transform([questions])
    score = cosine_similarity(user_q, vectors)

    with st.chat_message("assistant"):
        if score.max() < 0.3:
            st.write("Sorry,I DON'T KNOW")
        else:
            st.write(answers[score.argmax()])