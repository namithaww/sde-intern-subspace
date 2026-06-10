from ocean import get_similar_companies
from prospeo import get_executives, enrich_person
from brevo import send_email

domain = input("Enter the domain name: ")

companies = get_similar_companies(domain)
companies = companies[:1]

for company in companies:

    executives = get_executives(company)

    if not executives:
        print("No executives found or rate limited")
        continue

    print(f"\nCompany: {company}")

    for executive in executives:

        email = enrich_person(
            executive["person_id"]
        )

        print({
            "name": executive["name"],
            "role": executive["role"],
            "email": email
        })

        if email:

            subject = "Introduction from Namitha Solutions"

            html_content = f"""
            <h3>Hi {executive['name']},</h3>

            <p>
            I came across {company} and wanted to connect regarding potential opportunities.
            </p>

            <p>
            Looking forward to hearing from you.
            </p>

            <p>
            Regards,<br>
            Namitha
            </p>
            """

            print(f"\nName: {executive['name']}")
            print(f"Email: {email}")

            choice = input("Send email? (y/n): ")

            if choice.lower() == "y":

                print(f"Sending email to {email}")

                result = send_email(
                    email,
                    subject,
                    html_content
                )

                print("Email sent:", result)

            else:
                print("Skipped")