def build_announcement_email(title: str, caption: str):
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=ce5028c4-9d0d-4f52-82d0-5e1055893cc0"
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
    LOGO_URL = "https://firebasestorage.googleapis.com/v0/b/fesconnecthub-site.firebasestorage.app/o/app_file%2Fic_launcher-playstore.png?alt=media&token=ce5028c4-9d0d-4f52-82d0-5e1055893cc0"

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
