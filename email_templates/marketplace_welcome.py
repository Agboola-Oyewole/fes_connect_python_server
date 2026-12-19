from .constants import CAMPUS_CONNECT_LOGO_URL


def build_marketplace_welcome_email(username: str) -> str:
    """Email template welcoming a new Campus Connect (marketplace) user"""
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
                src="{CAMPUS_CONNECT_LOGO_URL}"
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


def build_marketplace_welcome_text(username: str) -> str:
    """Plain-text fallback for build_marketplace_welcome_email"""
    return f"Welcome {username} to Campus Connect! Check your email client to view this message."
