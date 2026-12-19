from .constants import CAMPUS_CONNECT_LOGO_URL


def build_id_rejected_email(applicant_name: str) -> str:
    """Email template for applicant when their ID is rejected"""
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
                src="{CAMPUS_CONNECT_LOGO_URL}"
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


def build_id_rejected_text(applicant_name: str) -> str:
    """Plain-text fallback for build_id_rejected_email"""
    return f"""
Hi {applicant_name},

We couldn't verify your student ID at this time.

Common Issues:
- Photo quality may be blurry or unclear
- Information not fully visible
- Invalid or expired document

How to Submit a Better Photo:
1. Use good lighting
2. Place ID on solid surface
3. Ensure all text is clearly visible
4. Take photo straight-on
5. Include entire ID in frame

Resubmit your ID at: https://fes-marketplace.netlify.app/profile/verification

Need help? Contact: support@fesconnect.com

---
Campus Connect
© 2026 Campus Connect · University of Lagos
"""
