from .constants import CAMPUS_CONNECT_LOGO_URL


def build_invite_sent_email(freelancer_name: str, client_name: str, job_title: str) -> str:
    """Email template for freelancer when they receive a job invite"""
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


def build_invite_sent_text(freelancer_name: str, client_name: str, job_title: str) -> str:
    """Plain-text fallback for build_invite_sent_email"""
    return f"""
Campus Connect - New Job Invite

Hi {freelancer_name},

{client_name} invited you to a job!

Job: {job_title}

You were handpicked for this opportunity. Review the job details and accept or decline the invite.

View Invite: https://fes-marketplace.netlify.app/jobs/invites

Good luck!

---
Campus Connect
© 2026 Campus Connect · University of Lagos
"""
