from .constants import CAMPUS_CONNECT_LOGO_URL


def build_id_submitted_email(applicant_name: str, matric_no: str) -> str:
    """Email template for admin when a user submits their ID for verification"""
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


def build_id_submitted_text(applicant_name: str, matric_no: str) -> str:
    """Plain-text fallback for build_id_submitted_email"""
    return f"""
Campus Connect - ID Verification Request

A new student has submitted their ID for verification:

Name: {applicant_name}
Matric Number: {matric_no}
Status: PENDING REVIEW

Please review the submitted student ID and either approve or reject the verification request.

---
Campus Connect Admin Notification
© 2026 Campus Connect · University of Lagos
"""
