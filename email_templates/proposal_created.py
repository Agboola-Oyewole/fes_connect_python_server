from .constants import CAMPUS_CONNECT_LOGO_URL


def build_proposal_created_email(seller_name: str, buyer_name: str, listing_title: str, price: str) -> str:
    """Email template for seller when they receive a new proposal"""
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


def build_proposal_created_text(seller_name: str, buyer_name: str, listing_title: str, price: str) -> str:
    """Plain-text fallback for build_proposal_created_email"""
    return f"""
Campus Connect - New Proposal

Hi {seller_name},

You've received a new proposal from {buyer_name}!

Listing: {listing_title}
Proposed Price: ₦{price}

Review the proposal and respond through the chat. You can accept, counter-offer, or decline.

View Proposal: https://fes-marketplace.netlify.app/chats

---
Campus Connect
© 2026 Campus Connect · University of Lagos
"""
