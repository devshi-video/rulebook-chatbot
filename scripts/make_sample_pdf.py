"""Makes data/college-rules.pdf, a made-up rule book for the demo.

Run:  python scripts/make_sample_pdf.py
Edit PAGES below to change the rules. One entry = one PDF page.
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate

OUT = Path(__file__).resolve().parents[1] / "data" / "college-rules.pdf"

PAGES = [
    ("1. About This Rule Book", [
        "1.1 This rule book applies to every student of Demo College for the academic year 2026-27.",
        "1.2 Students must read the rules at the start of the year. Not knowing a rule is not accepted as a reason for breaking it.",
        "1.3 The Student Office answers questions about these rules from Monday to Friday, 10:00 am to 4:00 pm.",
        "1.4 If two rules seem to disagree, the decision of the Principal is final.",
    ]),
    ("2. Admission and Documents", [
        "2.1 Students must submit original mark sheets, a transfer certificate and four passport photos within 15 days of admission.",
        "2.2 Admission is cancelled if any submitted document is found to be false.",
        "2.3 A student who wants to change branch must apply after the second semester. A minimum CGPA of 8.0 is needed.",
        "2.4 A change of address or phone number must be reported to the Student Office within 7 days.",
    ]),
    ("3. Fees and Refunds", [
        "3.1 Semester fees must be paid by the 10th day of the semester.",
        "3.2 A late fee of Rs 100 per day is charged after the last date, up to a maximum of Rs 2,000.",
        "3.3 If a student leaves within 15 days of the semester start, 80 percent of the tuition fee is refunded.",
        "3.4 No refund is given after 30 days from the semester start.",
        "3.5 Fees can be paid by UPI, net banking or card. Cash is not accepted.",
    ]),
    ("4. Identity Card", [
        "4.1 Every student must wear the college identity card on campus at all times.",
        "4.2 A lost identity card must be reported within 2 days. A new card costs Rs 250.",
        "4.3 Lending an identity card to another person is a serious offence and leads to a fine of Rs 1,000.",
    ]),
    ("5. Library", [
        "5.1 The library is open from 8:00 am to 9:00 pm on working days and 10:00 am to 4:00 pm on Saturdays.",
        "5.2 A student can borrow up to 4 books at a time for 14 days.",
        "5.3 A fine of Rs 5 per day is charged for each book returned late.",
        "5.4 A lost book must be replaced with a new copy, or the student pays twice its price.",
        "5.5 Reference books and journals cannot be taken out of the library.",
    ]),
    ("6. Computer Labs", [
        "6.1 Food and drinks are not allowed inside computer labs.",
        "6.2 Students must log in only with their own account and must never share a password.",
        "6.3 Installing software without permission from the lab in-charge is not allowed.",
        "6.4 Labs are open until 8:00 pm. During project season they stay open until 10:00 pm.",
    ]),
    ("7. Hostel", [
        "7.1 Hostel residents must return by 9:30 pm. The main gate closes at that time.",
        "7.2 Night leave needs written permission from a parent and approval from the warden one day in advance.",
        "7.3 Visitors are allowed in the common room only, from 4:00 pm to 7:00 pm.",
        "7.4 Heaters, irons and electric cooking devices are not allowed in hostel rooms.",
        "7.5 The hostel mess serves dinner from 7:30 pm to 9:00 pm.",
    ]),
    ("8. Campus Conduct and Anti-Ragging", [
        "8.1 Ragging in any form is strictly banned, inside and outside the campus.",
        "8.2 A student found guilty of ragging is suspended at once and may be expelled.",
        "8.3 Ragging can be reported to the Anti-Ragging Committee at any hour. The name of the person reporting is kept private.",
        "8.4 Smoking, alcohol and drugs are banned on campus.",
        "8.5 Damage to college property is recovered from the student responsible.",
    ]),
    ("9. Mobile Phones and Dress Code", [
        "9.1 Mobile phones must be on silent mode in classrooms and in the library.",
        "9.2 A phone used during a lecture without permission can be kept by the teacher until the end of the day.",
        "9.3 Formal dress is required on presentation days and during campus placements.",
        "9.4 Closed shoes and a lab coat are compulsory in chemistry and workshop labs.",
    ]),
    ("10. Parking and Transport", [
        "10.1 Students can park two-wheelers in Parking Area B. A parking sticker costs Rs 300 per year.",
        "10.2 The speed limit on campus is 20 km per hour. A helmet is compulsory for two-wheeler riders.",
        "10.3 College buses leave the campus at 4:30 pm and 6:15 pm.",
    ]),
    ("11. Leave Rules", [
        "11.1 Leave of up to 2 days is approved by the class teacher.",
        "11.2 Leave of more than 2 days needs approval from the Head of Department.",
        "11.3 For medical leave, a doctor's certificate must be submitted within 3 days of returning to college.",
        "11.4 Students taking part in official sports or cultural events get duty leave.",
    ]),
    ("12. Attendance", [
        "12.1 A student must have at least 75 percent attendance in each subject to appear in the semester exam.",
        "12.2 A student with 65 to 74 percent attendance for medical reasons can apply to the Principal for relaxation.",
        "12.3 A student below 65 percent attendance cannot appear in the exam and must repeat the subject.",
        "12.4 A student who arrives more than 10 minutes late for a class is marked absent.",
        "12.5 Attendance is updated on the student portal every Friday.",
    ]),
    ("13. Examinations", [
        "13.1 Students must reach the exam hall 30 minutes before the exam starts. Nobody is allowed in after the first 30 minutes.",
        "13.2 The hall ticket and identity card are compulsory in the exam hall.",
        "13.3 Mobile phones and smart watches are banned in the exam hall.",
        "13.4 A student caught cheating gets zero marks in that subject and is reported to the Exam Committee.",
        "13.5 The passing mark is 40 percent in each subject.",
        "13.6 Rechecking of an answer sheet must be requested within 10 days of the result. The fee is Rs 500 per subject.",
        "13.7 A supplementary exam is held in July for students who fail in up to 3 subjects.",
    ]),
    ("14. Placements and Internships", [
        "14.1 Students need a CGPA of 6.5 or more and no active backlog to register for campus placements.",
        "14.2 A student who accepts an offer cannot attend further placement interviews.",
        "14.3 An internship of at least 6 weeks is compulsory before the final semester.",
        "14.4 The internship report must be submitted within 15 days of finishing the internship.",
    ]),
]


def footer(c, doc):
    c.saveState()
    c.setFillColor(colors.HexColor("#0B1220"))
    c.rect(0, A4[1] - 16 * mm, A4[0], 16 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(20 * mm, A4[1] - 10 * mm, "Demo College - Student Rule Book 2026-27")
    c.setFillColor(colors.HexColor("#64748B"))
    c.setFont("Helvetica", 9)
    c.drawString(20 * mm, 10 * mm, "Sample document for a coding project. Not a real college.")
    c.drawRightString(A4[0] - 20 * mm, 10 * mm, f"Page {doc.page}")
    c.restoreState()


def main():
    OUT.parent.mkdir(exist_ok=True)
    head = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=20, leading=26, textColor=colors.HexColor("#0E7490"), spaceAfter=16)
    body = ParagraphStyle("b", fontName="Helvetica", fontSize=12, leading=19, spaceAfter=11, textColor=colors.HexColor("#1B2433"))
    story = []
    for title, rules in PAGES:
        story.append(Paragraph(title, head))
        story += [Paragraph(r, body) for r in rules]
        story.append(PageBreak())
    SimpleDocTemplate(str(OUT), pagesize=A4, topMargin=30 * mm, bottomMargin=22 * mm, leftMargin=20 * mm, rightMargin=20 * mm,
                      title="Demo College Student Rule Book (sample)", author="Sample").build(story[:-1], onFirstPage=footer, onLaterPages=footer)
    print("Saved", OUT)


if __name__ == "__main__":
    main()
