import React, { useState } from 'react';

const API_BASE = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

const NoticeAlertSubscribe = ({ settings }) => {
  const [email, setEmail] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [statusMsg, setStatusMsg] = useState('');
  const [errorMsg, setErrorMsg] = useState('');

  const cfg = {
    alert_eyebrow: settings?.alert_eyebrow || 'Stay Updated',
    alert_title: settings?.alert_title || 'Notice & Regulatory Alert Service',
    alert_description:
      settings?.alert_description ||
      'Subscribe to receive automated statutory alerts whenever new Annual General Meeting notices, audited financial disclosures, or procurement tenders are officially gazetted.',
    alert_privacy_note:
      settings?.alert_privacy_note ||
      'We respect your privacy. Unsubscribe at any time with a single click.',
    desk_title: settings?.desk_title || 'Notice Verification Desk',
    desk_subtitle: settings?.desk_subtitle || 'Office of the Company Secretary',
    desk_description:
      settings?.desk_description ||
      'To verify the authenticity of any tender circular or shareholder notice issued under the seal of Silk Power Limited, contact compliance directly:',
    desk_email: settings?.desk_email || 'compliance@silkpower.com.np',
    desk_hotline: settings?.desk_hotline || '+977-1-6638120 (Ext. 104)',
    desk_location: settings?.desk_location || 'Registered Office, Bhaktapur',
  };

  const handleSubscribe = async (e) => {
    e.preventDefault();
    if (!email.trim() || submitting) return;

    setSubmitting(true);
    setErrorMsg('');
    setStatusMsg('');

    try {
      const res = await fetch(`${API_BASE}/api/notices/subscribe/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: email.trim() }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        throw new Error(data.error || data.email?.[0] || 'Subscription failed. Please try again.');
      }
      setStatusMsg(
        data.message ||
          'Thank you! Your email has been registered for Silk Power Limited statutory notice alerts.'
      );
      setEmail('');
    } catch (err) {
      setErrorMsg(err.message || 'Unable to subscribe right now. Please try again later.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="bg-brand-lightGray rounded-2xl p-8 sm:p-12 border border-gray-100">
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">

        {/* Left Side: Subscribe to Alerts (7 cols) */}
        <div className="lg:col-span-7">
          {cfg.alert_eyebrow && (
            <span className="text-[10px] font-bold tracking-[0.2em] text-brand-olive uppercase block mb-1">
              {cfg.alert_eyebrow}
            </span>
          )}
          <h2 className="text-2xl sm:text-3xl font-serif text-brand-maroon mb-2">
            {cfg.alert_title}
          </h2>
          {cfg.alert_description && (
            <p className="text-xs sm:text-sm text-gray-600 mb-6 max-w-xl leading-relaxed">
              {cfg.alert_description}
            </p>
          )}

          {statusMsg ? (
            <div className="p-4 bg-green-50 border border-green-200 rounded-xl text-xs text-green-800 flex items-center gap-3">
              <svg className="w-5 h-5 text-green-600 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 13l4 4L19 7" />
              </svg>
              <span>{statusMsg}</span>
            </div>
          ) : (
            <form onSubmit={handleSubscribe} className="flex flex-col sm:flex-row gap-2 max-w-md">
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="Enter your email address"
                className="bg-white border border-gray-200 rounded-full px-4 py-2.5 text-xs focus:outline-none focus:border-brand-maroon flex-grow"
                required
                disabled={submitting}
              />
              <button
                type="submit"
                disabled={submitting}
                className="bg-brand-maroon hover:bg-[#600000] text-white text-xs font-semibold px-6 py-2.5 rounded-full transition-colors shrink-0 shadow-xs cursor-pointer disabled:opacity-60"
              >
                {submitting ? 'Subscribing...' : 'Subscribe Alerts'}
              </button>
            </form>
          )}

          {errorMsg && (
            <p className="text-xs text-red-600 mt-2">{errorMsg}</p>
          )}

          {cfg.alert_privacy_note && (
            <p className="text-[11px] text-gray-400 mt-3">
              {cfg.alert_privacy_note}
            </p>
          )}
        </div>

        {/* Right Side: Compliance & Verification Desk (5 cols) */}
        <div className="lg:col-span-5 bg-white p-6 rounded-xl border border-gray-200 shadow-xs">
          <div className="flex items-center gap-3 mb-3">
            <div className="w-10 h-10 rounded-lg bg-gray-50 flex items-center justify-center text-brand-maroon">
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.5" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
              </svg>
            </div>
            <div>
              <h4 className="text-sm font-serif font-bold text-gray-900">{cfg.desk_title}</h4>
              {cfg.desk_subtitle && (
                <p className="text-[11px] text-gray-500">{cfg.desk_subtitle}</p>
              )}
            </div>
          </div>

          {cfg.desk_description && (
            <p className="text-xs text-gray-600 leading-relaxed mb-4">
              {cfg.desk_description}
            </p>
          )}

          <div className="space-y-2 text-xs">
            {cfg.desk_email && (
              <div className="flex items-center gap-2 text-gray-700">
                <span className="font-semibold text-gray-500 w-16">Direct:</span>
                <a href={`mailto:${cfg.desk_email}`} className="text-brand-maroon hover:underline font-medium">
                  {cfg.desk_email}
                </a>
              </div>
            )}
            {cfg.desk_hotline && (
              <div className="flex items-center gap-2 text-gray-700">
                <span className="font-semibold text-gray-500 w-16">Hotline:</span>
                <span className="font-medium">{cfg.desk_hotline}</span>
              </div>
            )}
            {cfg.desk_location && (
              <div className="flex items-center gap-2 text-gray-700">
                <span className="font-semibold text-gray-500 w-16">Location:</span>
                <span className="text-gray-600">{cfg.desk_location}</span>
              </div>
            )}
          </div>
        </div>

      </div>
    </section>
  );
};

export default NoticeAlertSubscribe;
