import urllib.parse
import re

def get_company_domain(website_url):
    """Extract domain from website URL."""
    if not website_url or not isinstance(website_url, str):
        return None
    url = website_url.strip()
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    try:
        parsed = urllib.parse.urlparse(url)
        netloc = parsed.netloc or parsed.path
        netloc = re.sub(r'^www\.', '', netloc)
        return netloc.split('/')[0]
    except Exception:
        return None

def get_company_logo_url(company_row):
    """
    Get high-quality logo URL for a company row.
    Priority: Clearbit Logo API → Logo.dev → Google Favicon (fallback)
    """
    website = company_row.get('website', '') if isinstance(company_row, dict) else company_row.get('website', '')
    domain = get_company_domain(website)

    if domain:
        # Clearbit returns full brand logos (128px+), not tiny favicons
        return f"https://logo.clearbit.com/{domain}"

    logo = company_row.get('company_logo', '') if isinstance(company_row, dict) else company_row.get('company_logo', '')
    if logo and isinstance(logo, str) and logo.startswith('http') and 'mkt.in' not in logo:
        return logo

    return None

def render_logo_html(company_name, logo_url=None, size=64):
    """Render HTML image badge with graceful fallback chain: logo → google favicon → company initials."""
    initials = "".join([w[0] for w in str(company_name).split() if w and w[0].isalnum()][:2]).upper()
    if not initials:
        initials = "NI"

    # Build Google favicon as secondary fallback URL
    domain = None
    google_fallback = ""

    if logo_url and "clearbit.com" in logo_url:
        domain = logo_url.replace("https://logo.clearbit.com/", "")
        google_fallback = f"https://www.google.com/s2/favicons?domain={domain}&sz=128"

    if logo_url:
        # Two-stage onerror: if Clearbit fails → try Google favicon → then show initials
        fallback_js = (
            f"if(this.dataset.tried){{this.style.display='none';this.nextElementSibling.style.display='flex';}}"
            f"else{{this.dataset.tried=1;this.src='{google_fallback}';}}"
        ) if google_fallback else "this.style.display='none';this.nextElementSibling.style.display='flex';"

        return f"""
        <div style="display:flex; align-items:center; justify-content:center; width:{size}px; height:{size}px; border-radius:14px; background:#ffffff; border:1px solid #e2e8f0; overflow:hidden; box-shadow:0 4px 12px rgba(0,0,0,0.08); flex-shrink:0;">
            <img src="{logo_url}" alt="{company_name} logo" style="max-width:85%; max-height:85%; object-fit:contain;" onerror="{fallback_js}"/>
            <div style="display:none; align-items:center; justify-content:center; width:100%; height:100%; background:linear-gradient(135deg, #1e293b, #0f172a); color:#ffffff; font-weight:700; font-size:{int(size*0.38)}px; font-family:'Inter',sans-serif; letter-spacing:1px;">{initials}</div>
        </div>
        """
    else:
        return f"""
        <div style="display:flex; align-items:center; justify-content:center; width:{size}px; height:{size}px; border-radius:14px; background:linear-gradient(135deg, #2563eb, #1d4ed8); color:#ffffff; font-weight:700; font-size:{int(size*0.38)}px; font-family:'Inter',sans-serif; letter-spacing:1px; box-shadow:0 4px 12px rgba(37,99,235,0.25); flex-shrink:0;">
            {initials}
        </div>
        """

