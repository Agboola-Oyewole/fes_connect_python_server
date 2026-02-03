def build_announcement_email(title: str, caption: str):
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore-fes.png?alt=media&token=6e9f9d1b-db9a-4e01-9e18-1a7b12ddf681"
    # Preprocess caption
    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{title}</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#eef1f4; font-family: 'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="FES Connect"
                width="60"
                height="60"
                style="display:block; margin-bottom:0px; border-radius: 15px;"
              />
            </td>
          </tr>

          <!-- Content -->
          <tr>
            <td style="padding:35px 32px;">
              <p style="margin:0; font-size:12px; letter-spacing:3px; color:#555;">
                                            {title}
                                        </p>

              <p style="color:#374151; font-size:15.5px; line-height:1.7;">
                {caption}
              </p>


              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px;">
                <tr>
                  <td style="background:#f9fafb; border-left:4px solid #000000; padding:14px;">
                    <p style="margin:0; font-size:14px; color:#111827; font-size: 12px;">
                      📎 Supporting documents (if any) are attached to this email.
                    </p>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- Divider -->
          <tr>
            <td style="height:1px; background:#e5e7eb;"></td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This announcement was sent via FES Connect.
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 FES Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_welcome_email(username: str):
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore-fes.png?alt=media&token=6e9f9d1b-db9a-4e01-9e18-1a7b12ddf681"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Welcome to FES Connect</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="FES Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Welcome Message -->
          <tr>
            <td style="padding:35px 32px;">
              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                Welcome, {username}!
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                You've successfully joined <strong>FES Connect</strong>, your gateway to staying updated with faculty news, events, and resources.
              </p>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                Start exploring now and never miss important updates from the University of Lagos!
              </p>

              <div style="text-align:center; margin-top:28px;">
                <a href="https://fes-connect-hub.netlify.app/" style="background:#000000; color:#ffffff; padding:12px 28px; text-decoration:none; border-radius:6px; font-weight:500;">
                  Get Started
                </a>
              </div>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This email was sent via FES Connect.
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 FES Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_marketplace_welcome_email(username: str):
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Welcome to Campus Connect</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="Campus Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Welcome Message -->
          <tr>
            <td style="padding:35px 32px;">
              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                Welcome to Campus Connect, {username}! 🎉
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                You've successfully joined <strong>Campus Connect</strong> – your campus marketplace reimagined. Buy, sell, and connect with fellow students in a safe, simple, and seamless way.
              </p>

              <!-- Feature Cards -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div style="display:flex; align-items:start;">
                      <span style="font-size:24px; margin-right:12px;">🛍️</span>
                      <div>
                        <h3 style="margin:0 0 6px; font-size:16px; color:#111827;">Browse Marketplace</h3>
                        <p style="margin:0; font-size:14px; color:#6b7280; line-height:1.5;">
                          Discover textbooks, electronics, furniture, clothing, sports equipment, and more from verified students and faculty members.
                        </p>
                      </div>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div style="display:flex; align-items:start;">
                      <span style="font-size:24px; margin-right:12px;">💰</span>
                      <div>
                        <h3 style="margin:0 0 6px; font-size:16px; color:#111827;">List Items Easily</h3>
                        <p style="margin:0; font-size:14px; color:#6b7280; line-height:1.5;">
                          Snap a photo, set your price, and your listing is live. Selling has never been this simple.
                        </p>
                      </div>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div style="display:flex; align-items:start;">
                      <span style="font-size:24px; margin-right:12px;">💬</span>
                      <div>
                        <h3 style="margin:0 0 6px; font-size:16px; color:#111827;">Secure Messaging</h3>
                        <p style="margin:0; font-size:14px; color:#6b7280; line-height:1.5;">
                          Chat directly with buyers and sellers through our built-in messaging system. Negotiate prices and arrange meetups all in one place.
                        </p>
                      </div>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div style="display:flex; align-items:start;">
                      <span style="font-size:24px; margin-right:12px;">🔒</span>
                      <div>
                        <h3 style="margin:0 0 6px; font-size:16px; color:#111827;">Verified Users Only</h3>
                        <p style="margin:0; font-size:14px; color:#6b7280; line-height:1.5;">
                          Trade with confidence. All users are verified members of your university community using their student email.
                        </p>
                      </div>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px;">
                    <div style="display:flex; align-items:start;">
                      <span style="font-size:24px; margin-right:12px;">⭐</span>
                      <div>
                        <h3 style="margin:0 0 6px; font-size:16px; color:#111827;">Build Your Reputation</h3>
                        <p style="margin:0; font-size:14px; color:#6b7280; line-height:1.5;">
                          Our transparent rating and review system helps you build trust. A good rating helps other students trust you for future trades.
                        </p>
                      </div>
                    </div>
                  </td>
                </tr>
              </table>

              <!-- Quick Start Tips -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; border-left:4px solid #000000; background:#fffbeb; padding:16px; border-radius:4px;">
                <tr>
                  <td>
                    <h3 style="margin:0 0 12px; font-size:16px; color:#92400e;">
                      💡 Quick Start Tips
                    </h3>
                    <ul style="margin:0; padding-left:20px; color:#78350f; font-size:14px; line-height:1.8;">
                      <li>Complete your profile to build trust with other students</li>
                      <li>Upload clear, well-lit photos when listing items</li>
                      <li>Be responsive and honest in your communications</li>
                      <li>Arrange meetups in safe, public locations on campus during daytime</li>
                      <li>Always bring a friend if possible and trust your instincts</li>
                    </ul>
                  </td>
                </tr>
              </table>


              <div style="text-align:center; margin-top:32px;">
                <a href="https://campusconnectsite.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  Start Exploring Marketplace
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                Campus Connect is completely free to use – no listing fees, transaction fees, or hidden charges. <br/>
                Need help? Email us at <a href="mailto:fesconnectapp@gmail.com" style="color:#000000; text-decoration:none;">fesconnectapp@gmail.com</a>
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                Your Campus Marketplace Reimagined
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 Campus Connect · Built by students, for students
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_id_submitted_email(applicant_name: str, matric_no: str):
    """Email template for admin when a user submits their ID for verification"""
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>New ID Verification Request</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="Campus Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Main Content -->
          <tr>
            <td style="padding:35px 32px;">
              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                🆔 New ID Verification Request
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                A student has submitted their ID for verification and is awaiting approval.
              </p>

              <!-- Applicant Info Card -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#f9fafb; border-radius:8px; border-left:4px solid #000000;">
                <tr>
                  <td style="padding:20px;">
                    <h3 style="margin:0 0 16px; font-size:16px; color:#111827;">
                      Applicant Details
                    </h3>
                    <table width="100%" cellpadding="0" cellspacing="0">
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Name:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{applicant_name}</span>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Matric Number:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{matric_no}</span>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Status:</strong>
                          <span style="background:#fef3c7; color:#92400e; padding:4px 12px; border-radius:12px; font-size:12px; font-weight:600; margin-left:8px;">PENDING REVIEW</span>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>

              <!-- Action Required Notice -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:20px; background:#eff6ff; border-radius:8px; border-left:4px solid #3b82f6;">
                <tr>
                  <td style="padding:16px;">
                    <p style="margin:0; color:#1e40af; font-size:14px; line-height:1.6;">
                      <strong>⚡ Action Required:</strong> Please review the submitted student ID and either approve or reject the verification request.
                    </p>
                  </td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:32px;">
                <a href="https://campusconnectsite.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  Review ID Verification
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                This is an automated notification from Campus Connect Admin Panel
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                Campus Connect Admin Notification
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 Campus Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_id_approved_email(applicant_name: str):
    """Email template for applicant when their ID is approved"""
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>ID Verification Approved</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="Campus Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Main Content -->
          <tr>
            <td style="padding:35px 32px;">
              <!-- Success Icon -->
              <div style="text-align:center; margin-bottom:24px;">
                <div style="display:inline-block; background:#dcfce7; width:80px; height:80px; border-radius:50%; position:relative;">
                  <span style="font-size:48px; line-height:80px;">✅</span>
                </div>
              </div>

              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                Congratulations, {applicant_name}!
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                Your student ID has been successfully verified. You're now a <strong>verified seller</strong> on Campus Connect!
              </p>

              <!-- Status Card -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#dcfce7; border-radius:8px; border-left:4px solid #16a34a;">
                <tr>
                  <td style="padding:20px; text-align:center;">
                    <p style="margin:0; color:#166534; font-size:16px; font-weight:600;">
                      🎉 Verification Status: APPROVED
                    </p>
                  </td>
                </tr>
              </table>

              <!-- What's Next Section -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px;">
                <tr>
                  <td>
                    <h3 style="margin:0 0 16px; font-size:18px; color:#111827;">
                      What You Can Do Now:
                    </h3>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div>
                      <span style="font-size:24px; margin-right:12px;">📝</span>
                      <strong style="color:#111827; font-size:15px;">Create Listings</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Start listing your items for sale and reach thousands of students on campus.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div>
                      <span style="font-size:24px; margin-right:12px;">💬</span>
                      <strong style="color:#111827; font-size:15px;">Connect with Buyers</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Use our secure messaging system to communicate with interested buyers.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px;">
                    <div>
                      <span style="font-size:24px; margin-right:12px;">⭐</span>
                      <strong style="color:#111827; font-size:15px;">Build Your Reputation</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Earn positive reviews and become a trusted seller in the community.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <!-- Tips Box -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#fffbeb; border-radius:8px; border-left:4px solid #f59e0b;">
                <tr>
                  <td style="padding:16px;">
                    <h4 style="margin:0 0 12px; color:#92400e; font-size:15px;">
                      💡 Pro Seller Tips
                    </h4>
                    <ul style="margin:0; padding-left:20px; color:#78350f; font-size:14px; line-height:1.8;">
                      <li>Take clear, well-lit photos of your items</li>
                      <li>Write detailed, honest descriptions</li>
                      <li>Set fair, competitive prices</li>
                      <li>Respond quickly to buyer inquiries</li>
                    </ul>
                  </td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:32px;">
                <a href="https://campusconnectsite.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  Create Your First Listing
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                Questions? Contact us at <a href="mailto:support@fesconnect.com" style="color:#000000; text-decoration:none;">support@fesconnect.com</a>
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This email was sent via Campus Connect
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 Campus Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_id_rejected_email(applicant_name: str):
    """Email template for applicant when their ID is rejected"""
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>ID Verification Issue</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="Campus Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Main Content -->
          <tr>
            <td style="padding:35px 32px;">
              <!-- Alert Icon -->
              <div style="text-align:center; margin-bottom:24px;">
                <div style="display:inline-block; background:#fee2e2; width:80px; height:80px; border-radius:50%; position:relative;">
                  <span style="font-size:48px; line-height:80px;">⚠️</span>
                </div>
              </div>

              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                ID Verification Needs Attention
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                Hi {applicant_name}, we couldn't verify your student ID at this time.
              </p>

              <!-- Status Card -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#fee2e2; border-radius:8px; border-left:4px solid #dc2626;">
                <tr>
                  <td style="padding:20px; text-align:center;">
                    <p style="margin:0; color:#991b1b; font-size:16px; font-weight:600;">
                      ❌ Verification Status: NEEDS RESUBMISSION
                    </p>
                  </td>
                </tr>
              </table>

              <!-- Common Issues Section -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px;">
                <tr>
                  <td>
                    <h3 style="margin:0 0 16px; font-size:18px; color:#111827;">
                      Common Issues:
                    </h3>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">📸</span>
                      <strong style="color:#111827; font-size:15px;">Photo Quality</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        The image may be blurry, too dark, or unclear. Ensure good lighting and focus.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">🆔</span>
                      <strong style="color:#111827; font-size:15px;">Information Not Visible</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Your name, matric number, or photo may be cut off or obstructed.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">✅</span>
                      <strong style="color:#111827; font-size:15px;">Invalid Document</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Please ensure you're uploading a valid University student ID.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <!-- How to Submit Section -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#dbeafe; border-radius:8px; border-left:4px solid #3b82f6;">
                <tr>
                  <td style="padding:16px;">
                    <h4 style="margin:0 0 12px; color:#1e40af; font-size:15px;">
                      📝 How to Submit a Better Photo
                    </h4>
                    <ul style="margin:0; padding-left:20px; color:#1e3a8a; font-size:14px; line-height:1.8;">
                      <li>Use good lighting (natural light works best)</li>
                      <li>Place your ID on a solid, contrasting surface</li>
                      <li>Ensure all text and photos are clearly visible</li>
                      <li>Take the photo straight-on (avoid angles)</li>
                      <li>Make sure the entire ID is in the frame</li>
                    </ul>
                  </td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:32px;">
                <a href="https://campusconnectsite.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  Resubmit Your ID
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                Need help? Contact support at <a href="mailto:support@fesconnect.com" style="color:#000000; text-decoration:none;">support@fesconnect.com</a>
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This email was sent via Campus Connect
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 Campus Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_proposal_created_email(seller_name: str, buyer_name: str, listing_title: str, price: str):
    """Email template for seller when they receive a new proposal"""
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>New Proposal Received</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="Campus Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Main Content -->
          <tr>
            <td style="padding:35px 32px;">
              <!-- Icon -->
              <div style="text-align:center; margin-bottom:24px;">
                <div style="display:inline-block; background:#dcfce7; width:80px; height:80px; border-radius:50%; position:relative;">
                  <span style="font-size:48px; line-height:80px;">📨</span>
                </div>
              </div>

              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                New Proposal Received!
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                Hi {seller_name}, you've received a new proposal from a buyer!
              </p>

              <!-- Proposal Details Card -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#f9fafb; border-radius:8px; border-left:4px solid #000000;">
                <tr>
                  <td style="padding:20px;">
                    <h3 style="margin:0 0 16px; font-size:16px; color:#111827;">
                      Proposal Details
                    </h3>
                    <table width="100%" cellpadding="0" cellspacing="0">
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">From:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{buyer_name}</span>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Listing:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{listing_title}</span>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Proposed Price:</strong>
                          <span style="color:#16a34a; font-size:16px; font-weight:600; margin-left:8px;">₦{price}</span>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>

              <!-- Next Steps -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#eff6ff; border-radius:8px; border-left:4px solid #3b82f6;">
                <tr>
                  <td style="padding:16px;">
                    <h4 style="margin:0 0 12px; color:#1e40af; font-size:15px;">
                      💡 What's Next?
                    </h4>
                    <p style="margin:0; color:#1e3a8a; font-size:14px; line-height:1.6;">
                      Review the proposal and respond to the buyer through the chat. You can accept, counter-offer, or decline the proposal.
                    </p>
                  </td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:32px;">
                <a href="https://campusconnectsite.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  View Proposal
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                Respond quickly to maintain a good seller reputation!
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This email was sent via Campus Connect
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 Campus Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_invite_sent_email(freelancer_name: str, client_name: str, job_title: str):
    """Email template for freelancer when they receive a job invite"""
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>New Job Invite</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="Campus Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Main Content -->
          <tr>
            <td style="padding:35px 32px;">
              <!-- Icon -->
              <div style="text-align:center; margin-bottom:24px;">
                <div style="display:inline-block; background:#dbeafe; width:80px; height:80px; border-radius:50%; position:relative;">
                  <span style="font-size:48px; line-height:80px;">💼</span>
                </div>
              </div>

              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                You've Been Invited to a Job!
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                Hi {freelancer_name}, <strong>{client_name}</strong> thinks you'd be perfect for their job!
              </p>

              <!-- Invite Details Card -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#f9fafb; border-radius:8px; border-left:4px solid #000000;">
                <tr>
                  <td style="padding:20px;">
                    <h3 style="margin:0 0 16px; font-size:16px; color:#111827;">
                      Job Details
                    </h3>
                    <table width="100%" cellpadding="0" cellspacing="0">
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Client:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{client_name}</span>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Job:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{job_title}</span>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>

              <!-- Why This Matters -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px;">
                <tr>
                  <td>
                    <h3 style="margin:0 0 16px; font-size:18px; color:#111827;">
                      Why This is Great:
                    </h3>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">⭐</span>
                      <strong style="color:#111827; font-size:15px;">You Were Handpicked</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        The client specifically chose you based on your profile and skills.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">🚀</span>
                      <strong style="color:#111827; font-size:15px;">Quick Response Advantage</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Responding quickly increases your chances of securing the job.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <!-- Action Required -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#fffbeb; border-radius:8px; border-left:4px solid #f59e0b;">
                <tr>
                  <td style="padding:16px;">
                    <p style="margin:0; color:#92400e; font-size:14px; line-height:1.6;">
                      <strong>⏰ Action Required:</strong> Review the job details and accept or decline the invite. Don't keep the client waiting!
                    </p>
                  </td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:32px;">
                <a href="https://campusconnectsite.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  View Invite
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                Good luck! We're rooting for you! 🎉
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This email was sent via Campus Connect
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 Campus Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_invite_accepted_email(client_name: str, freelancer_name: str, job_title: str):
    """Email template for client when freelancer accepts their invite"""
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Invite Accepted</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="Campus Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Main Content -->
          <tr>
            <td style="padding:35px 32px;">
              <!-- Success Icon -->
              <div style="text-align:center; margin-bottom:24px;">
                <div style="display:inline-block; background:#dcfce7; width:80px; height:80px; border-radius:50%; position:relative;">
                  <span style="font-size:48px; line-height:80px;">🎉</span>
                </div>
              </div>

              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                Great News, {client_name}!
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                <strong>{freelancer_name}</strong> has accepted your job invite!
              </p>

              <!-- Status Card -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#dcfce7; border-radius:8px; border-left:4px solid #16a34a;">
                <tr>
                  <td style="padding:20px; text-align:center;">
                    <p style="margin:0; color:#166534; font-size:16px; font-weight:600;">
                      ✅ Invite Accepted
                    </p>
                  </td>
                </tr>
              </table>

              <!-- Job Details -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#f9fafb; border-radius:8px; border-left:4px solid #000000;">
                <tr>
                  <td style="padding:20px;">
                    <h3 style="margin:0 0 16px; font-size:16px; color:#111827;">
                      Job Details
                    </h3>
                    <table width="100%" cellpadding="0" cellspacing="0">
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Freelancer:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{freelancer_name}</span>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Job:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{job_title}</span>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>

              <!-- Next Steps -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px;">
                <tr>
                  <td>
                    <h3 style="margin:0 0 16px; font-size:18px; color:#111827;">
                      What's Next:
                    </h3>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">💬</span>
                      <strong style="color:#111827; font-size:15px;">Start Communication</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Reach out to discuss project details, timeline, and deliverables.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">📋</span>
                      <strong style="color:#111827; font-size:15px;">Set Clear Expectations</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Clarify requirements, deadlines, and payment terms early on.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:32px;">
                <a href="https://campusconnectsite.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  View Job Details
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                Wishing you a successful collaboration! 🚀
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This email was sent via Campus Connect
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 Campus Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_invite_declined_email(client_name: str, freelancer_name: str, job_title: str):
    """Email template for client when freelancer declines their invite"""
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Invite Declined</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,401,500,701,900&display=swap" rel="stylesheet">
</head>

<body style="margin:0; padding:0; background-color:#f5f5f5; font-family:'Satoshi', sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center" style="padding:40px 15px;">

        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

          <!-- Brand Header -->
          <tr>
            <td align="center" style="background:#000000; padding:24px;">
              <img
                src="{LOGO_URL}"
                alt="Campus Connect"
                width="60"
                height="60"
                style="display:block; border-radius:15px;"
              />
            </td>
          </tr>

          <!-- Main Content -->
          <tr>
            <td style="padding:35px 32px;">
              <!-- Icon -->
              <div style="text-align:center; margin-bottom:24px;">
                <div style="display:inline-block; background:#fef3c7; width:80px; height:80px; border-radius:50%; position:relative;">
                  <span style="font-size:48px; line-height:80px;">📋</span>
                </div>
              </div>

              <h2 style="margin:0; font-size:22px; color:#111827; text-align:center;">
                Invite Update
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                Hi {client_name}, <strong>{freelancer_name}</strong> has declined your job invite.
              </p>

              <!-- Status Card -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#fef3c7; border-radius:8px; border-left:4px solid #f59e0b;">
                <tr>
                  <td style="padding:20px; text-align:center;">
                    <p style="margin:0; color:#92400e; font-size:16px; font-weight:600;">
                      ℹ️ Invite Declined
                    </p>
                  </td>
                </tr>
              </table>

              <!-- Job Details -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#f9fafb; border-radius:8px; border-left:4px solid #000000;">
                <tr>
                  <td style="padding:20px;">
                    <h3 style="margin:0 0 16px; font-size:16px; color:#111827;">
                      Job Details
                    </h3>
                    <table width="100%" cellpadding="0" cellspacing="0">
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Freelancer:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{freelancer_name}</span>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:8px 0;">
                          <strong style="color:#6b7280; font-size:14px;">Job:</strong>
                          <span style="color:#111827; font-size:14px; margin-left:8px;">{job_title}</span>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>

              <!-- Don't Worry Section -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px;">
                <tr>
                  <td>
                    <h3 style="margin:0 0 16px; font-size:18px; color:#111827;">
                      Don't Worry!
                    </h3>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">🔍</span>
                      <strong style="color:#111827; font-size:15px;">Find Other Talent</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Browse our marketplace to find other qualified freelancers who might be a great fit.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px;">
                    <div>
                      <span style="font-size:20px; margin-right:12px;">📢</span>
                      <strong style="color:#111827; font-size:15px;">Post Publicly</strong>
                      <p style="margin:8px 0 0; font-size:14px; color:#6b7280; line-height:1.5;">
                        Consider posting your job publicly to receive applications from interested freelancers.
                      </p>
                    </div>
                  </td>
                </tr>
              </table>

              <!-- Tip -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px; background:#dbeafe; border-radius:8px; border-left:4px solid #3b82f6;">
                <tr>
                  <td style="padding:16px;">
                    <p style="margin:0; color:#1e40af; font-size:14px; line-height:1.6;">
                      <strong>💡 Tip:</strong> Freelancers may decline for various reasons like schedule conflicts or skill mismatch. Keep searching for the perfect match!
                    </p>
                  </td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:32px;">
                <a href="https://campusconnectsite.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  Find Other Freelancers
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                We're here to help you find the right talent!
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This email was sent via Campus Connect
              </p>
              <p style="margin:6px 0 0; font-size:12px; color:#9ca3af;">
                © 2026 Campus Connect · University of Lagos
              </p>
            </td>
          </tr>

        </table>

      </td>
    </tr>
  </table>
</body>
</html>
"""
