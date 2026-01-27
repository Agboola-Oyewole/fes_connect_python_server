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
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=c02a7274-8705-4516-88ef-a50687a90588"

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
                You’ve successfully joined <strong>FES Connect</strong>, your gateway to staying updated with faculty news, events, and resources.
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
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=ce5028c4-9d0d-4f52-82d0-5e1055893cc0"

    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Welcome to FES Marketplace</title>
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
                alt="FES Marketplace"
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
                Welcome to FES Marketplace, {username}! 🎉
              </h2>

              <p style="color:#374151; font-size:15px; line-height:1.7; text-align:center; margin-top:16px;">
                You've successfully joined the <strong>FES Marketplace</strong> – your trusted platform for buying and selling within the University of Lagos community.
              </p>

              <!-- Feature Cards -->
              <table width="100%" cellpadding="0" cellspacing="0" style="margin-top:28px;">
                <tr>
                  <td style="padding:16px; background:#f9fafb; border-radius:8px; margin-bottom:12px;">
                    <div style="display:flex; align-items:start;">
                      <span style="font-size:24px; margin-right:12px;">🛍️</span>
                      <div>
                        <h3 style="margin:0 0 6px; font-size:16px; color:#111827;">Browse Items</h3>
                        <p style="margin:0; font-size:14px; color:#6b7280; line-height:1.5;">
                          Discover books, electronics, fashion, and more from verified students and faculty.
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
                      <span style="font-size:24px; margin-right:12px;">💼</span>
                      <div>
                        <h3 style="margin:0 0 6px; font-size:16px; color:#111827;">Sell Your Items</h3>
                        <p style="margin:0; font-size:14px; color:#6b7280; line-height:1.5;">
                          List items for sale and connect with buyers in your university community.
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
                      <span style="font-size:24px; margin-right:12px;">🔒</span>
                      <div>
                        <h3 style="margin:0 0 6px; font-size:16px; color:#111827;">Safe & Secure</h3>
                        <p style="margin:0; font-size:14px; color:#6b7280; line-height:1.5;">
                          Verified users, secure messaging, and trusted transactions within your campus.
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
                      <li>Complete your profile to build trust</li>
                      <li>Upload clear photos when listing items</li>
                      <li>Use our secure chat to communicate with buyers/sellers</li>
                      <li>Meet in safe, public locations on campus</li>
                    </ul>
                  </td>
                </tr>
              </table>

              <div style="text-align:center; margin-top:32px;">
                <a href="https://fes-marketplace.netlify.app/" style="background:#000000; color:#ffffff; padding:14px 32px; text-decoration:none; border-radius:8px; font-weight:600; display:inline-block; font-size:15px;">
                  Start Exploring Marketplace
                </a>
              </div>

              <p style="color:#9ca3af; font-size:13px; text-align:center; margin-top:24px; line-height:1.6;">
                Need help? Contact us at <a href="mailto:support@fesconnect.com" style="color:#000000; text-decoration:none;">support@fesconnect.com</a>
              </p>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:22px; text-align:center; background:#fafafa; border-top:1px solid #e5e7eb;">
              <p style="margin:0; font-size:12px; color:#6b7280;">
                This email was sent via FES Marketplace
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
