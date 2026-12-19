from .constants import CAMPUS_CONNECT_LOGO_URL


def build_invite_accepted_email(client_name: str, freelancer_name: str, job_title: str) -> str:
    """Email template for client when freelancer accepts their invite"""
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


def build_invite_accepted_text(client_name: str, freelancer_name: str, job_title: str) -> str:
    """Plain-text fallback for build_invite_accepted_email"""
    return f"""
Campus Connect - Invite Accepted

Great news, {client_name}!

{freelancer_name} has accepted your job invite for "{job_title}"!

What's Next:
- Start communication to discuss project details
- Set clear expectations on timeline and deliverables
- Clarify payment terms

View Job: https://fes-marketplace.netlify.app/jobs

Wishing you a successful collaboration!

---
Campus Connect
© 2026 Campus Connect · University of Lagos
"""
