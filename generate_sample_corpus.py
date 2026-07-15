"""
generate_sample_corpus.py
--------------------------------
Generates a 50-document sample PDF corpus (5 categories x 10 PDFs) so the
NLP pipeline notebook can be demonstrated end-to-end.

>>> REPLACE THIS WITH YOUR OWN 50 REAL PDF DOCUMENTS FOR SUBMISSION <<<

Just create folders like:
    dataset_pdfs/Technology/*.pdf
    dataset_pdfs/Sports/*.pdf
    dataset_pdfs/Health/*.pdf
    dataset_pdfs/Business/*.pdf
    dataset_pdfs/Education/*.pdf
and drop your own real PDFs in there instead of running this script.
"""

import os
import random
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

random.seed(42)

OUT_DIR = "dataset_pdfs"

CATEGORY_SENTENCES = {
    "Technology": [
        "Artificial intelligence and machine learning are transforming modern software development.",
        "Cloud computing platforms allow companies to scale their infrastructure quickly and efficiently.",
        "Cybersecurity researchers discovered a new vulnerability affecting millions of devices worldwide.",
        "Programming languages like Python and JavaScript remain popular among developers in 2024.",
        "The new smartphone features a faster processor, improved camera, and longer battery life.",
        "Data scientists use neural networks to build accurate predictive models for businesses.",
        "Open source software continues to drive innovation across the technology industry.",
        "Quantum computing promises to solve problems that are impossible for classical computers.",
        "Robotics engineers are designing autonomous drones for delivery and inspection tasks.",
        "The company announced a major update to its operating system with enhanced privacy features.",
        "You can read more at https://technews.example.com or email support@technews.example.com for details.",
        "Nearly 78 percent of enterprises plan to increase their technology budget by 2025.",
        "Semiconductor manufacturers are investing billions of dollars in new chip fabrication plants.",
        "Virtual reality headsets are becoming more affordable for everyday consumers this year.",
        "Blockchain technology is being explored for secure supply chain tracking applications.",
    ],
    "Sports": [
        "The national football team secured a thrilling victory in the final match of the tournament.",
        "Basketball fans gathered to watch the championship game between the two rival cities.",
        "The athlete broke the world record in the one hundred meter sprint during the summer games.",
        "Cricket teams from twelve countries are competing in this year's world cup tournament.",
        "The coach praised the players for their outstanding teamwork and dedication this season.",
        "Tennis stars will compete for the grand slam title at the upcoming international open.",
        "The marathon attracted thousands of runners who trained for months to complete the race.",
        "Olympic swimmers set new personal bests during the qualifying rounds this week.",
        "The local sports club opened a new training facility for young athletes in the region.",
        "Fans can check match schedules at https://sportsupdate.example.com or contact info@sportsupdate.example.com.",
        "The team's win percentage improved by 45 percent compared to last season.",
        "Injuries have forced several key players to sit out the remaining matches this month.",
        "The stadium was renovated to hold over sixty thousand spectators for major events.",
        "Youth academies are focusing on skill development rather than early competition results.",
        "The championship trophy was presented to the winning captain after a dramatic final.",
    ],
    "Health": [
        "Regular exercise and a balanced diet significantly reduce the risk of chronic diseases.",
        "Doctors recommend at least eight hours of sleep for better mental and physical health.",
        "The hospital introduced a new program to help patients manage diabetes more effectively.",
        "Researchers found that mindfulness meditation can reduce stress and anxiety levels.",
        "Vaccination campaigns have successfully lowered the spread of several infectious diseases.",
        "Nutritionists advise reducing sugar intake to maintain a healthy body weight.",
        "The clinic offers free health checkups for elderly patients every weekend this month.",
        "Mental health awareness programs are being introduced in schools across the country.",
        "Studies show that drinking enough water daily improves concentration and energy levels.",
        "For appointments visit https://healthcare.example.com or email clinic@healthcare.example.com.",
        "About 62 percent of adults report improved wellbeing after regular physical activity.",
        "Doctors warn that skipping breakfast regularly can negatively affect metabolism.",
        "New research links poor sleep quality to a higher risk of heart disease.",
        "Physical therapists design personalized recovery plans for patients after surgery.",
        "Public health officials urge citizens to get their annual flu vaccination this season.",
    ],
    "Business": [
        "The company reported a significant increase in quarterly revenue driven by strong sales.",
        "Small businesses are adopting digital marketing strategies to reach more customers online.",
        "The stock market experienced volatility following the central bank's interest rate decision.",
        "Entrepreneurs are seeking venture capital funding to expand their startup operations.",
        "The merger between the two firms is expected to close by the end of the fiscal year.",
        "Supply chain disruptions have increased operational costs for many manufacturers.",
        "The annual report highlighted a thirty percent growth in international market share.",
        "Corporate leaders are prioritizing sustainability initiatives to meet investor expectations.",
        "The retail sector saw a sharp rise in consumer spending during the holiday season.",
        "For investment inquiries visit https://bizinsights.example.com or email invest@bizinsights.example.com.",
        "Analysts predict a 15 percent increase in exports over the next fiscal year.",
        "The company plans to hire five hundred new employees across its regional offices.",
        "Shareholders approved the new strategic plan during the annual general meeting.",
        "Economic experts discussed inflation trends at the international finance summit.",
        "The startup secured a major partnership deal that will accelerate its growth plans.",
    ],
    "Education": [
        "Universities are integrating online learning platforms to complement traditional classrooms.",
        "The ministry announced new scholarships for students pursuing degrees in science and technology.",
        "Teachers are adopting interactive teaching methods to improve student engagement in class.",
        "Research shows that early childhood education has a lasting impact on academic success.",
        "The university launched a new research center focused on artificial intelligence and robotics.",
        "Students are encouraged to develop critical thinking skills through project based learning.",
        "The school district introduced a new curriculum emphasizing coding and digital literacy.",
        "Higher education institutions are expanding access through affordable online degree programs.",
        "Faculty members published new findings on effective strategies for remote learning.",
        "For admissions details visit https://eduportal.example.com or email admissions@eduportal.example.com.",
        "Enrollment in vocational training programs increased by 25 percent this academic year.",
        "The library extended its hours to support students preparing for final examinations.",
        "Educational researchers are studying the long term effects of screen time on learning.",
        "The college partnered with local industries to offer internships to graduating seniors.",
        "Parents and teachers collaborated on a new initiative to reduce dropout rates in schools.",
    ],
}

styles = getSampleStyleSheet()


def make_pdf(path, title, paragraphs):
    doc = SimpleDocTemplate(path, pagesize=A4)
    story = [Paragraph(title, styles["Title"]), Spacer(1, 12)]
    for p in paragraphs:
        story.append(Paragraph(p, styles["Normal"]))
        story.append(Spacer(1, 8))
    doc.build(story)


def main():
    total = 0
    for category, bank in CATEGORY_SENTENCES.items():
        cat_dir = os.path.join(OUT_DIR, category)
        os.makedirs(cat_dir, exist_ok=True)
        for i in range(1, 11):
            k = random.randint(6, 9)
            chosen = random.sample(bank, k)
            random.shuffle(chosen)
            fname = f"{category.lower()}_doc_{i:02d}.pdf"
            fpath = os.path.join(cat_dir, fname)
            make_pdf(fpath, f"{category} Document {i}", chosen)
            total += 1
    print(f"Generated {total} sample PDFs across {len(CATEGORY_SENTENCES)} categories in '{OUT_DIR}/'")


if __name__ == "__main__":
    main()
