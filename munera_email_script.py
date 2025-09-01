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
import getpass

class MUNERAEmailSender:
    def __init__(self, sender_email, sender_password=None, email_provider="outlook"):
        """
        Initialize the email sender with provider-specific settings
        
        Args:
            sender_email (str): Your email address
            sender_password (str): Your email password or app password (if None, will prompt)
            email_provider (str): "outlook", "gmail", or "custom"
        """
        self.sender_email = sender_email
        self.sender_password = sender_password or getpass.getpass(f"Enter password for {sender_email}: ")
        
        # Configure SMTP settings based on provider
        if email_provider.lower() == "outlook":
            self.smtp_server = "smtp-mail.outlook.com"
            self.smtp_port = 587
            self.provider_name = "Outlook/Office365"
        elif email_provider.lower() == "gmail":
            self.smtp_server = "smtp.gmail.com"
            self.smtp_port = 587
            self.provider_name = "Gmail"
        else:
            # Custom settings
            self.smtp_server = input("Enter SMTP server: ")
            self.smtp_port = int(input("Enter SMTP port (usually 587): "))
            self.provider_name = "Custom"
        
        # Set up logging
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(f'munera_email_log_{timestamp}.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
        print(f"Configured for {self.provider_name}")
        print(f"SMTP Server: {self.smtp_server}:{self.smtp_port}")

    def test_connection(self):
        """
        Test SMTP connection and authentication
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            print("Testing SMTP connection...")
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender_email, self.sender_password)
            server.quit()
            self.logger.info(f"SMTP connection test successful for {self.provider_name}")
            print("✅ Connection successful!")
            return True
        except Exception as e:
            self.logger.error(f"SMTP connection test failed: {str(e)}")
            print(f"❌ Authentication failed: {str(e)}")
            
            if "outlook" in self.smtp_server.lower():
                print("\n🔧 Solutions for Outlook/Office365:")
                print("1. Try generating an App Password:")
                print("   - Go to https://account.microsoft.com/security")
                print("   - Sign in with your account")
                print("   - Security → Advanced security options → App passwords")
                print("   - Generate App Password for 'Mail'")
                print("2. If App Password is not available:")
                print("   - Contact GEHU IT to enable App Passwords")
                print("   - Ask IT to enable SMTP AUTH for the account")
                print("3. For university accounts, IT approval may be required")
            elif "gmail" in self.smtp_server.lower():
                print("\n🔧 Solutions for Gmail:")
                print("1. Enable 2-Factor Authentication")
                print("2. Generate App Password:")
                print("   - Go to https://myaccount.google.com/apppasswords")
                print("   - Generate password for 'Mail'")
                print("   - Use the 16-character app password")
                print("3. Never use your regular Gmail password")
            
            return False

    def create_email_content(self, institute_name, is_backup_email=False):
        """
        Create the email content with personalized institute name
        
        Args:
            institute_name (str): Name of the institute
            is_backup_email (bool): Whether this is sent from backup email
            
        Returns:
            str: HTML formatted email content
        """
        backup_note = ""
        if is_backup_email:
            backup_note = """
            <div style="background-color: #fff3cd; padding: 10px; border-radius: 5px; margin: 10px 0; border-left: 4px solid #ffc107;">
                <p style="margin: 0; color: #856404;">
                    <strong>Note:</strong> This email is sent from a personal account on behalf of WordWhims Club, 
                    Graphic Era Hill University, Bhimtal for official MUNERA 2025 conference invitation.
                </p>
            </div>
            """
        
        email_content = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                {backup_note}
                
                <div style="text-align: center; margin-bottom: 20px;">
                    <h2 style="color: #2c3e50; margin: 0;">🏛️ Invitation to MUNERA 2025</h2>
                    <h3 style="color: #27ae60; margin: 5px 0;">Model United Nations Conference</h3>
                    <p style="font-style: italic; color: #7f8c8d;">"From discord to diplomacy: shaping peace through dialogue"</p>
                </div>
                
                <p><strong>Respected Sir/Ma'am,</strong></p>
                
                <p>Greetings from <strong>Graphic Era Hill University, Bhimtal</strong>.</p>
                
                <p>It gives us immense pleasure to invite <strong>{institute_name}</strong> to participate in the <strong>GEHU Bhimtal Model United Nations 2025 (MUNERA)</strong>, organised by the WordWhims Club of our university, scheduled for <strong>15th and 16th November, 2025</strong> at our beautiful Bhimtal campus.</p>
                
                <p>MUNERA 2025 aims to bring together students from colleges, universities, and schools to simulate United Nations committees, providing a platform to engage in thoughtful debate on global issues, enhance public speaking and critical thinking skills, and develop deeper understanding of international relations.</p>
                
                <div style="background-color: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #28a745;">
                    <h3 style="color: #2c3e50; margin-top: 0;">📅 Event Details</h3>
                    <table style="width: 100%; border-collapse: collapse;">
                        <tr><td style="padding: 5px 0;"><strong>Event Name:</strong></td><td>MUNERA 2025</td></tr>
                        <tr><td style="padding: 5px 0;"><strong>Dates:</strong></td><td>15th-16th November, 2025</td></tr>
                        <tr><td style="padding: 5px 0;"><strong>Venue:</strong></td><td>Graphic Era Hill University, Bhimtal Campus</td></tr>
                        <tr><td style="padding: 5px 0;"><strong>Theme:</strong></td><td>"From discord to diplomacy: shaping peace through dialogue"</td></tr>
                        <tr><td style="padding: 5px 0;"><strong>Registration Fee:</strong></td><td>₹1,500 per delegate</td></tr>
                        <tr><td style="padding: 5px 0;"><strong>Campus Ranking:</strong></td><td>11th Most Beautiful Campus in India</td></tr>
                    </table>
                </div>

                <div style="background-color: #e3f2fd; padding: 20px; border-radius: 8px; margin: 20px 0;">
                    <h3 style="color: #1976d2; margin-top: 0;">👥 Eligibility</h3>
                    <ul style="margin: 0; padding-left: 20px;">
                        <li><strong>Class 11th & 12th students</strong></li>
                        <li><strong>College students</strong> (all years and courses)</li>
                        <li><strong>Anyone with passion</strong> for debate, diplomacy & global affairs</li>
                    </ul>
                </div>

                <div style="background-color: #fff3cd; padding: 20px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #ffc107;">
                    <h3 style="color: #856404; margin-top: 0;">🏆 Exciting Prizes & Benefits</h3>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                        <div>
                            <h4 style="color: #856404; margin: 5px 0;">💰 Cash Prizes:</h4>
                            <ul style="margin: 0; padding-left: 15px;">
                                <li>Best Delegate: ₹10,000</li>
                                <li>High Commendation: ₹7,000</li>
                                <li>Special Mention: ₹3,000</li>
                            </ul>
                        </div>
                        <div>
                            <h4 style="color: #856404; margin: 5px 0;">🎖️ Additional Benefits:</h4>
                            <ul style="margin: 0; padding-left: 15px;">
                                <li>Participation Certificates</li>
                                <li>Networking Opportunities</li>
                                <li>Skill Development</li>
                                <li>Social Media Recognition</li>
                            </ul>
                        </div>
                    </div>
                </div>

                <div style="background-color: #f3e5f5; padding: 20px; border-radius: 8px; margin: 20px 0;">
                    <h3 style="color: #7b1fa2; margin-top: 0;">🏛️ Committees Available</h3>
                    <ul style="margin: 0; padding-left: 20px; columns: 2; column-gap: 20px;">
                        <li>UNFCCC (Climate Change)</li>
                        <li>UNDP (Development Programme)</li>
                        <li>UNHRC (Human Rights Council)</li>
                        <li>UNCSW (Status of Women)</li>
                        <li>Lok Sabha (Parliament of India)</li>
                        <li>ECOFIN (Economic Affairs)</li>
                        <li>International Press (IP)</li>
                    </ul>
                </div>
                
                <p style="font-size: 16px; color: #2c3e50;">We would be <strong>honoured</strong> by the participation of <strong>{institute_name}</strong> in this intellectually stimulating event.</p>
                
                <p>Kindly find attached the detailed event brochure. <strong>Registration is now open!</strong> Seats are filling up fast, so we encourage early registration to secure your preferred committee.</p>
                
                <div style="background-color: #e8f4fd; padding: 20px; border-radius: 8px; margin: 20px 0; border: 2px solid #2196f3;">
                    <h3 style="color: #1976d2; margin-top: 0; text-align: center;">📞 Contact Information</h3>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px;">
                        <div>
                            <h4 style="color: #1976d2; margin: 5px 0;">📧 Official Email:</h4>
                            <p style="margin: 0;"><a href="mailto:bhimtal.mun@gehu.ac.in">bhimtal.mun@gehu.ac.in</a></p>
                            
                            <h4 style="color: #1976d2; margin: 15px 0 5px 0;">🌐 Website:</h4>
                            <p style="margin: 0;"><a href="https://munera2025.vercel.app/">https://munera2025.vercel.app/</a></p>
                            
                            <h4 style="color: #1976d2; margin: 15px 0 5px 0;">📝 Register Now:</h4>
                            <p style="margin: 0;"><a href="https://forms.gle/QR4pXivgW35zDCbx6" style="background-color: #4CAF50; color: white; padding: 8px 15px; text-decoration: none; border-radius: 5px;">Register Here</a></p>
                        </div>
                        <div>
                            <h4 style="color: #1976d2; margin: 5px 0;">📱 Contact Numbers:</h4>
                            <ul style="margin: 0; padding-left: 15px; line-height: 1.8;">
                                <li><strong>Director General:</strong><br>+91 70608 71677 (Ayush Joshi)</li>
                                <li><strong>Head of Delegate Affairs:</strong><br>+91 87550 58526 (Piyush Palariya)</li>
                                <li><strong>Chief Advisor:</strong><br>+91 99973 96399 (Shrey Nagpal)</li>
                            </ul>
                            
                            <h4 style="color: #1976d2; margin: 15px 0 5px 0;">📸 Follow Us:</h4>
                            <p style="margin: 0;"><a href="https://www.instagram.com/munera_gehu">@munera_gehu</a></p>
                        </div>
                    </div>
                </div>

                <div style="background-color: #e8f5e8; padding: 15px; border-radius: 8px; margin: 20px 0; text-align: center;">
                    <h4 style="color: #2e7d32; margin: 0 0 10px 0;">⏰ Important Dates</h4>
                    <p style="margin: 0; font-size: 16px;">
                        <strong>Registration Open:</strong> 23rd August, 2025<br>
                        <strong>Conference:</strong> 15th-16th November, 2025
                    </p>
                </div>
                
                <p style="font-size: 16px;">We look forward to your kind cooperation and participation in making MUNERA 2025 a resounding success.</p>
                
                <p style="margin-top: 30px;">
                    <strong>Best regards,</strong><br>
                    <strong>WordWhims Club</strong><br>
                    <strong>Graphic Era Hill University, Bhimtal</strong><br>
                    <strong>Sattal Road, PO: Bhowali (Bhimtal), Nainital, Uttarakhand, India</strong>
                </p>
                
                <div style="text-align: center; margin-top: 30px; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 8px;">
                    <p style="font-style: italic; font-size: 18px; margin: 0;">"From discord to diplomacy: shaping peace through dialogue"</p>
                    <p style="font-size: 14px; margin: 5px 0 0 0;">🏛️ 11th Most Beautiful Campus in India 🏛️</p>
                </div>
            </div>
        </body>
        </html>
        """
        return email_content

    def send_email(self, recipient_email, institute_name, brochure_path, is_backup_email=False):
        """
        Send email to a single recipient
        
        Args:
            recipient_email (str): Recipient's email address
            institute_name (str): Name of the institute
            brochure_path (str): Path to the brochure PDF file
            is_backup_email (bool): Whether this is sent from backup email
            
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
            html_content = self.create_email_content(institute_name, is_backup_email)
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
            
            self.logger.info(f"✅ Email sent successfully to {institute_name} ({recipient_email})")
            print(f"✅ Sent to {institute_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Failed to send email to {institute_name} ({recipient_email}): {str(e)}")
            print(f"❌ Failed to send to {institute_name}: {str(e)}")
            return False

    def send_bulk_emails(self, excel_file_path, brochure_path, delay_between_emails=5, is_backup_email=False):
        """
        Send emails to multiple recipients from Excel file
        
        Args:
            excel_file_path (str): Path to Excel file with institute details
            brochure_path (str): Path to the brochure PDF file
            delay_between_emails (int): Delay in seconds between emails
            is_backup_email (bool): Whether this is sent from backup email
            
        Returns:
            dict: Summary of email sending results
        """
        try:
            # Read Excel file
            df = pd.read_excel(excel_file_path)
            
            # Try to identify the correct columns
            institute_col = None
            email_col = None
            
            print(f"Available columns: {list(df.columns)}")
            
            for col in df.columns:
                col_lower = col.lower().strip()
                if any(word in col_lower for word in ['institute', 'institution', 'college', 'school', 'university', 'name']):
                    institute_col = col
                elif any(word in col_lower for word in ['email', 'mail', 'e-mail']):
                    email_col = col
            
            if institute_col is None or email_col is None:
                print("Could not auto-detect columns. Please select manually:")
                print("Available columns:")
                for i, col in enumerate(df.columns):
                    print(f"{i+1}. {col}")
                
                inst_choice = int(input("Enter number for Institute Name column: ")) - 1
                email_choice = int(input("Enter number for Email column: ")) - 1
                
                institute_col = df.columns[inst_choice]
                email_col = df.columns[email_choice]
            
            self.logger.info(f"Using columns - Institute: '{institute_col}', Email: '{email_col}'")
            print(f"Found {len(df)} institutes in the Excel file")
            print(f"Using columns - Institute: '{institute_col}', Email: '{email_col}'")
            
            # Initialize counters
            successful_emails = 0
            failed_emails = 0
            failed_institutes = []
            
            print(f"\nStarting to send {len(df)} emails...")
            print("=" * 50)
            
            # Send emails
            for index, row in df.iterrows():
                institute_name = str(row[institute_col]).strip()
                recipient_email = str(row[email_col]).strip()
                
                # Skip empty rows
                if pd.isna(row[institute_col]) or pd.isna(row[email_col]) or not recipient_email:
                    self.logger.warning(f"Skipping row {index + 1}: Missing institute name or email")
                    print(f"⏭️ Skipping row {index + 1}: Missing data")
                    continue
                
                print(f"\n📧 Sending email {index + 1}/{len(df)} to {institute_name}...")
                
                # Send email
                if self.send_email(recipient_email, institute_name, brochure_path, is_backup_email):
                    successful_emails += 1
                else:
                    failed_emails += 1
                    failed_institutes.append(institute_name)
                
                # Add delay to avoid being flagged as spam (except for the last email)
                if index < len(df) - 1:
                    print(f"⏱️ Waiting {delay_between_emails} seconds before next email...")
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
            print(f"Error in bulk email sending: {str(e)}")
            return None

def choose_email_provider():
    """
    Let user choose email provider and configure accordingly
    """
    print("Choose your email provider:")
    print("1. Outlook/Office365 (bhimtal.mun@gehu.ac.in)")
    print("2. Gmail (personal backup)")
    print("3. Custom SMTP settings")
    
    choice = input("Enter your choice (1-3): ").strip()
    
    if choice == "1":
        sender_email = "bhimtal.mun@gehu.ac.in"
        provider = "outlook"
        print(f"✅ Selected: {sender_email}")
    elif choice == "2":
        sender_email = input("Enter your Gmail address: ").strip()
        provider = "gmail"
        print("📝 For Gmail, you MUST use App Password:")
        print("   1. Enable 2FA: https://myaccount.google.com/security")
        print("   2. Generate App Password: https://myaccount.google.com/apppasswords")
    else:
        sender_email = input("Enter your email address: ").strip()
        provider = "custom"
    
    return sender_email, provider

def get_file_paths():
    """
    Get file paths from user with validation
    """
    print("\n📁 Setting up file paths...")
    
    # Excel file path
    while True:
        excel_path = input("Enter path to Excel file with institute list: ").strip().replace('"', '')
        if os.path.exists(excel_path):
            print(f"✅ Excel file found: {excel_path}")
            break
        else:
            print(f"❌ File not found: {excel_path}")
            print("Please check the path and try again.")
    
    # Brochure path
    while True:
        brochure_path = input("Enter path to MUNERA brochure PDF: ").strip().replace('"', '')
        if os.path.exists(brochure_path):
            print(f"✅ Brochure found: {brochure_path}")
            break
        else:
            print(f"❌ File not found: {brochure_path}")
            choice = input("Continue without brochure? (y/n): ").lower()
            if choice == 'y':
                brochure_path = ""
                break
    
    return excel_path, brochure_path

def main():
    """
    Main function to run the email automation
    """
    print("🏛️ MUNERA 2025 Email Automation Script 🏛️")
    print("=" * 60)
    print("Graphic Era Hill University, Bhimtal")
    print("Model United Nations Conference")
    print("=" * 60)
    
    # Choose email provider
    sender_email, provider = choose_email_provider()
    
    # Get file paths
    excel_file, brochure_file = get_file_paths()
    
    # Create email sender instance
    email_sender = MUNERAEmailSender(sender_email, email_provider=provider)
    
    # Test connection first
    print("\n🔍 Testing email connection...")
    if not email_sender.test_connection():
        print("\n❌ Connection failed. Please fix the issues and try again.")
        
        retry = input("\nWould you like to try with a different email provider? (y/n): ").lower()
        if retry == 'y':
            main()  # Restart the process
        return
    
    print("\n✅ Connection successful! Proceeding with bulk email sending...")
    
    # Configure sending options
    delay = int(input("Enter delay between emails in seconds (recommended: 3-5): ") or "3")
    
    # Determine if this is a backup email
    is_backup = provider == "gmail" or "@gmail.com" in sender_email.lower()
    
    print(f"\n📤 Starting email campaign...")
    print(f"📊 Excel file: {excel_file}")
    print(f"📎 Brochure: {brochure_file if brochure_file else 'None (no attachment)'}")
    print(f"⏱️ Delay: {delay} seconds between emails")
    
    input("\nPress Enter to start sending emails...")
    
    # Send bulk emails
    summary = email_sender.send_bulk_emails(excel_file, brochure_file, delay, is_backup)
    
    if summary:
        print("\n" + "=" * 60)
        print("📊 EMAIL CAMPAIGN SUMMARY")
        print("=" * 60)
        print(f"📧 Total institutes: {summary['total_emails']}")
        print(f"✅ Successful emails: {summary['successful_emails']}")
        print(f"❌ Failed emails: {summary['failed_emails']}")
        print(f"📈 Success rate: {(summary['successful_emails']/summary['total_emails']*100):.1f}%")
        
        if summary['failed_institutes']:
            print(f"\n❌ Failed institutes ({len(summary['failed_institutes'])}):")
            for i, institute in enumerate(summary['failed_institutes'], 1):
                print(f"   {i}. {institute}")
                
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        print(f"\n📋 Detailed logs saved to: munera_email_log_{timestamp}.log")
        
        if summary['failed_emails'] > 0:
            print(f"\n💡 Tips for failed emails:")
            print(f"   - Check email addresses in Excel file")
            print(f"   - Some email servers may block bulk emails")
            print(f"   - Try sending failed ones individually")
        
    else:
        print("❌ Email campaign failed. Please check the logs for details.")
    
    print(f"\n🎉 MUNERA 2025 email campaign completed!")
    print(f"Thank you for organizing this amazing MUN conference! 🏛️")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️ Email campaign interrupted by user.")
        print("Partial progress has been logged.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        print("Please check the log file for detailed error information.")

"""
🔧 SETUP INSTRUCTIONS:

1. 📦 Install Required Packages:
   pip install pandas openpyxl

2. 📧 Email Setup Options:

   OPTION A - University Outlook (bhimtal.mun@gehu.ac.in):
   - Go to https://account.microsoft.com/security
   - Generate App Password for Mail
   - Use App Password in script (NOT regular password)
   - If App Password not available, contact GEHU IT

   OPTION B - Gmail Backup:
   - Enable 2FA on your Google account
   - Generate App Password: https://myaccount.google.com/apppasswords
   - Use personal Gmail temporarily

3. 📁 Prepare Files:
   - Excel file with institute names and email addresses
   - MUNERA brochure PDF file
   - Ensure file paths are correct

4. 🚀 Run Script:
   python munera_email_script.py

5. 📊 Expected Output:
   - Connection test results
   - Progress updates for each email
   - Final summary with success/failure counts
   - Detailed log file

🛡️ SECURITY NOTES:
- Never hardcode passwords in scripts
- Use App Passwords, not regular passwords
- Keep delay between emails (3-5 seconds minimum)
- Start with small test batch first

📞 SUPPORT:
If issues persist, contact:
- GEHU IT for university email setup
- Check logs for specific error messages
- Verify Excel file format and content

🎯 SUCCESS TIPS:
- Test with 2-3 emails first
- Use App Passwords (crucial for both Gmail & Outlook)
- Ensure stable internet connection
- Run during off-peak hours for better delivery rates
"""