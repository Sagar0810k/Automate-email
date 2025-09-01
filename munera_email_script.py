import smtplib
import pandas as pd
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import time
import logging
from datetime import datetime

class MUNERAEmailSender:
    def __init__(self, sender_email, sender_password, smtp_server="smtp.gmail.com", smtp_port=587):
        """
        Initialize the email sender
        
        Args:
            sender_email (str): Your email address
            sender_password (str): Your email password or app password
            smtp_server (str): SMTP server (default: Gmail)
            smtp_port (int): SMTP port (default: 587 for Gmail)
        """
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        
        # Set up logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(f'munera_email_log_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def create_email_content(self, institute_name):
        """
        Create the email content with personalized institute name
        
        Args:
            institute_name (str): Name of the institute
            
        Returns:
            str: HTML formatted email content
        """
        email_content = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <h2 style="color: #2c3e50; text-align: center;">Invitation to MUNERA 2025</h2>
                <h3 style="color: #27ae60;">Model United Nations Conference</h3>
                
                <p><strong>Respected Sir/Ma'am,</strong></p>
                
                <p>Greetings from <strong>Graphic Era Hill University, Bhimtal</strong>.</p>
                
                <p>It gives us immense pleasure to invite <strong>{institute_name}</strong> to participate in the <strong>GEHU Bhimtal Model United Nations 2025 (MUNERA)</strong>, organised by the WordWhims Club of our university, and the event is scheduled on <strong>15th and 16th November, 2025</strong> at our university campus in Bhimtal.</p>
                
                <p>MUNERA 2025 aims to bring together students of various colleges, universities, and from various schools to simulate United Nations committees. This event will provide students with a platform to engage in thoughtful debate on global issues, enhance their public speaking and critical thinking skills, and develop a deeper understanding of international relations.</p>
                
                <div style="background-color: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="color: #2c3e50; margin-top: 0;">Event Details:</h3>
                    <ul style="list-style-type: none; padding-left: 0;">
                        <li><strong>Event Name:</strong> MUNERA</li>
                        <li><strong>Dates:</strong> 15th-16th November, 2025</li>
                        <li><strong>Venue:</strong> Graphic Era Hill University, Bhimtal Campus</li>
                        <li><strong>Eligibility:</strong>
                            <ul style="margin-top: 5px;">
                                <li>Class 11th</li>
                                <li>Class 12th</li>
                                <li>College students (all year and courses)</li>
                            </ul>
                        </li>
                    </ul>
                </div>
                
                <p>We would be honoured by the participation of <strong>{institute_name}</strong> in this intellectually stimulating event.</p>
                
                <p>Kindly find attached the event brochure for further details. If you require any additional information, please feel free to contact us:</p>
                
                <div style="background-color: #e8f4fd; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <h3 style="color: #2c3e50; margin-top: 0;">Contact Information:</h3>
                    <ul style="list-style-type: none; padding-left: 0;">
                        <li><strong>Email:</strong> bhimtal.mun@gehu.ac.in</li>
                        <li><strong>Phone:</strong> 7060871677 (Director General)</li>
                        <li style="margin-left: 60px;">8755058526 (Head of Delegate Affairs)</li>
                        <li style="margin-left: 60px;">9997396399 (Chief Advisor)</li>
                        <li><strong>Instagram:</strong> <a href="https://www.instagram.com/munera_gehu">https://www.instagram.com/munera_gehu</a></li>
                        <li><strong>Website:</strong> <a href="https://munera2025.vercel.app/">https://munera2025.vercel.app/</a></li>
                    </ul>
                </div>
                
                <p>We look forward to your kind cooperation and participation in making MUNERA 2025 a resounding success.</p>
                
                <p style="margin-top: 30px;">
                    <strong>Best regards,</strong><br>
                    <strong>WordWhims Club</strong><br>
                    <strong>Graphic Era Hill University, Bhimtal</strong>
                </p>
                
                <div style="text-align: center; margin-top: 30px; padding: 20px; background-color: #f1f2f6; border-radius: 5px;">
                    <p style="font-style: italic; color: #7f8c8d;">"From discord to diplomacy: shaping peace through dialogue"</p>
                </div>
            </div>
        </body>
        </html>
        """
        return email_content

    def send_email(self, recipient_email, institute_name, brochure_path):
        """
        Send email to a single recipient
        
        Args:
            recipient_email (str): Recipient's email address
            institute_name (str): Name of the institute
            brochure_path (str): Path to the brochure PDF file
            
        Returns:
            bool: True if email sent successfully, False otherwise
        """
        try:
            # Create message container
            msg = MIMEMultipart('alternative')
            msg['From'] = self.sender_email
            msg['To'] = recipient_email
            msg['Subject'] = "Invitation to MUNERA 2025 - Model United Nations Conference at GEHU Bhimtal"

            # Create the HTML content
            html_content = self.create_email_content(institute_name)
            html_part = MIMEText(html_content, 'html')
            msg.attach(html_part)

            # Attach brochure if file exists
            if os.path.exists(brochure_path):
                with open(brochure_path, "rb") as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())

                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename= "MUNERA_2025_Brochure.pdf"'
                )
                msg.attach(part)
                self.logger.info(f"Brochure attached for {institute_name}")
            else:
                self.logger.warning(f"Brochure file not found at {brochure_path}")

            # Connect to server and send email
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()  # Enable security
            server.login(self.sender_email, self.sender_password)
            
            text = msg.as_string()
            server.sendmail(self.sender_email, recipient_email, text)
            server.quit()
            
            self.logger.info(f"Email sent successfully to {institute_name} ({recipient_email})")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to send email to {institute_name} ({recipient_email}): {str(e)}")
            return False

    def send_bulk_emails(self, excel_file_path, brochure_path, delay_between_emails=5):
        """
        Send emails to multiple recipients from Excel file
        
        Args:
            excel_file_path (str): Path to Excel file with institute details
            brochure_path (str): Path to the brochure PDF file
            delay_between_emails (int): Delay in seconds between emails to avoid spam detection
            
        Returns:
            dict: Summary of email sending results
        """
        try:
            # Read Excel file
            df = pd.read_excel(excel_file_path)
            
            # Expected column names (adjust based on your Excel file structure)
            # Common variations: 'Institute Name', 'Institution Name', 'College Name', etc.
            # 'Email', 'Email Address', 'Contact Email', etc.
            
            # Try to identify the correct columns
            institute_col = None
            email_col = None
            
            for col in df.columns:
                col_lower = col.lower().strip()
                if any(word in col_lower for word in ['institute', 'institution', 'college', 'school', 'university', 'name']):
                    institute_col = col
                elif any(word in col_lower for word in ['email', 'mail', 'e-mail']):
                    email_col = col
            
            if institute_col is None or email_col is None:
                available_cols = list(df.columns)
                self.logger.error(f"Could not identify institute and email columns. Available columns: {available_cols}")
                print(f"Available columns in Excel file: {available_cols}")
                print("Please ensure your Excel file has columns for institute names and email addresses")
                return None
            
            self.logger.info(f"Using columns - Institute: '{institute_col}', Email: '{email_col}'")
            print(f"Found {len(df)} institutes in the Excel file")
            print(f"Using columns - Institute: '{institute_col}', Email: '{email_col}'")
            
            # Initialize counters
            successful_emails = 0
            failed_emails = 0
            failed_institutes = []
            
            # Send emails
            for index, row in df.iterrows():
                institute_name = str(row[institute_col]).strip()
                recipient_email = str(row[email_col]).strip()
                
                # Skip empty rows
                if pd.isna(row[institute_col]) or pd.isna(row[email_col]) or not recipient_email:
                    self.logger.warning(f"Skipping row {index + 1}: Missing institute name or email")
                    continue
                
                print(f"Sending email {index + 1}/{len(df)} to {institute_name}...")
                
                # Send email
                if self.send_email(recipient_email, institute_name, brochure_path):
                    successful_emails += 1
                else:
                    failed_emails += 1
                    failed_institutes.append(institute_name)
                
                # Add delay to avoid being flagged as spam (except for the last email)
                if index < len(df) - 1:
                    print(f"Waiting {delay_between_emails} seconds before next email...")
                    time.sleep(delay_between_emails)
            
            # Summary
            summary = {
                'total_emails': len(df),
                'successful_emails': successful_emails,
                'failed_emails': failed_emails,
                'failed_institutes': failed_institutes
            }
            
            self.logger.info(f"Email sending completed. Success: {successful_emails}, Failed: {failed_emails}")
            return summary
            
        except Exception as e:
            self.logger.error(f"Error in bulk email sending: {str(e)}")
            return None

def main():
    """
    Main function to run the email automation
    """
    print("MUNERA 2025 Email Automation Script")
    print("=" * 40)
    
    # Configuration - Update these with your details
    SENDER_EMAIL = "your_email@gmail.com"  # Replace with your email
    SENDER_PASSWORD = "your_app_password"   # Replace with your app password
    EXCEL_FILE_PATH = "institutes_list.xlsx"  # Replace with your Excel file path
    BROCHURE_PATH = "MUNERA_Brochure.pdf"    # Replace with your brochure file path
    
    # Validate file paths
    if not os.path.exists(EXCEL_FILE_PATH):
        print(f"Error: Excel file not found at {EXCEL_FILE_PATH}")
        print("Please ensure the Excel file path is correct")
        return
    
    if not os.path.exists(BROCHURE_PATH):
        print(f"Warning: Brochure file not found at {BROCHURE_PATH}")
        print("Emails will be sent without attachment")
    
    # Create email sender instance
    email_sender = MUNERAEmailSender(SENDER_EMAIL, SENDER_PASSWORD)
    
    # Send bulk emails
    print(f"Starting bulk email sending...")
    print(f"Excel file: {EXCEL_FILE_PATH}")
    print(f"Brochure: {BROCHURE_PATH}")
    print()
    
    summary = email_sender.send_bulk_emails(EXCEL_FILE_PATH, BROCHURE_PATH, delay_between_emails=3)
    
    if summary:
        print("\n" + "=" * 40)
        print("EMAIL SENDING SUMMARY")
        print("=" * 40)
        print(f"Total institutes: {summary['total_emails']}")
        print(f"Successful emails: {summary['successful_emails']}")
        print(f"Failed emails: {summary['failed_emails']}")
        
        if summary['failed_institutes']:
            print("\nFailed institutes:")
            for institute in summary['failed_institutes']:
                print(f"  - {institute}")
    else:
        print("Email sending failed. Please check the logs for details.")

if __name__ == "__main__":
    main()

