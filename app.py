
# Terms & Conditions Red Flag Checker (Demo App - Enhanced)

import re
import streamlit as st

# --- Red Flag Rules Dictionary with Explanations ---
red_flags = {
    "Cancellation & Refunds": [
        (r"non[- ]?refundable", "Non-refundable purchases can leave you stuck with a product or service you don't want, with no way to recover your money."),
        (r"final sale", "'Final sale' means you waive your right to return or exchange the item, no matter what."),
        (r"no cancellations", "No cancellation policies lock you in even if your circumstances change."),
        (r"refund.*sole discretion", "Refunds being at their discretion means they can deny it anytime without reason.")
    ],
    "Auto-Renewal": [
        (r"automatically renew", "Services that auto-renew can silently charge your card without warning each cycle."),
        (r"without further notice", "Lack of renewal notice means you may get charged again without realizing it."),
        (r"recurring payment", "Recurring payments can pile up if you're not paying close attention."),
        (r"until canceled", "'Until canceled' means the burden is on you to stop the charges, not them.")
    ],
    "Data Collection": [
        (r"collect.*information", "The company may be tracking personal data and behaviors beyond what's obvious."),
        (r"share.*third parties", "Your data might be sold or shared with marketing partners."),
        (r"track.*location", "Tracking your location raises major privacy concerns."),
        (r"personal data", "Always check how your personal data is stored, shared, and protected.")
    ],
    "Arbitration": [
        (r"binding arbitration", "You give up your right to sue in court or join class-action lawsuits."),
        (r"waive.*class action", "Waiving class action rights makes it harder to hold companies accountable."),
        (r"venue shall be", "You may be forced to resolve disputes in another state or country."),
        (r"dispute.*resolved.*arbitration", "Dispute resolution clauses often favor the company, not you.")
    ],
    "Hidden Fees": [
        (r"inactivity fee", "You may be charged for not using the service — even if you forgot about it."),
        (r"restocking fee", "Returning items might cost you a fee even if you never used them."),
        (r"late payment", "Late fees can accumulate quickly, leading to unexpected bills."),
        (r"additional charges", "Watch for vague mentions of added charges—they’re often buried surprises.")
    ],
    "Unilateral Changes": [
        (r"we may update", "They can change the rules anytime, and you're still bound by them."),
        (r"without notice", "They don’t have to tell you when they change the terms."),
        (r"at our sole discretion", "This gives them total control, often at your expense."),
        (r"subject to change", "This creates uncertainty around your rights or access.")
    ],
    "Usage Limits": [
        (r"fair usage", "'Fair usage' may limit your service even if you paid for 'unlimited'."),
        (r"throttle", "They can slow your speeds if they decide you're using 'too much'."),
        (r"data cap", "A data cap restricts how much you can use before you're penalized."),
        (r"usage may be limited", "You might not get the full value of what you thought you were paying for.")
    ],
    "Intellectual Property": [
        (r"you grant us.*license", "You might be giving them the right to use your work however they want."),
        (r"royalty[- ]?free", "They don't have to pay you for using your content."),
        (r"irrevocable license", "You can't revoke your permission once it’s given, even if you leave."),
        (r"use.*your content", "They may use your photos, writing, or uploads for their gain.")
    ],
    "Account Termination": [
        (r"terminate.*at any time", "They can shut down your account without warning or reason."),
        (r"suspend.*without notice", "Losing access without notice can impact your files, services, or income."),
        (r"delete your account", "You may permanently lose access to your content or data."),
        (r"access may be revoked", "They reserve the right to deny you service at any time.")
    ],
    "Liability Disclaimer": [
        (r"not liable", "You may not be able to get compensation even if they’re clearly at fault."),
        (r"no warranty", "There’s no guarantee the product or service will work as expected."),
        (r"as is", "You're accepting it with all flaws — even ones they didn’t mention."),
        (r"disclaim all responsibility", "They reject responsibility for any harm their product or service causes.")
    ]
}

# --- Streamlit UI ---
st.title("🔍 Terms & Conditions Red Flag Checker")
st.markdown("Upload or paste Terms & Conditions text below. We'll scan it for consumer red flags.")

text_input = st.text_area("Paste your T&C text here:", height=300)

if st.button("Scan for Red Flags"):
    if not text_input.strip():
        st.warning("Please enter some Terms & Conditions text to analyze.")
    else:
        found_flags = {}
        for category, patterns in red_flags.items():
            for pattern, explanation in patterns:
                if re.search(pattern, text_input, re.IGNORECASE):
                    found_flags.setdefault(category, []).append((pattern, explanation))

        if found_flags:
            st.subheader("🚩 Red Flags Detected:")
            for category, matches in found_flags.items():
                st.markdown(f"### {category}")
                for pattern, explanation in matches:
                    st.markdown(f"- **Pattern Found:** `{pattern}`")
                    st.markdown(f"  - 🧠 *Why it matters:* {explanation}")
        else:
            st.success("✅ No major red flags found in this document.")
