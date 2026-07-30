'use client';

import React, { useState } from 'react';
import Link from 'next/link';

export default function ContactFormPage() {
  const [status, setStatus] = useState('');
  const [loading, setLoading] = useState(false);

  const handleFormspreeSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    setLoading(true);
    setStatus('Sending your message...');

    const form = e.currentTarget;
    const data = new FormData(form);

    try {
      const response = await fetch('https://formspree.io', {
        method: 'POST',
        body: data,
        headers: {
          'Accept': 'application/json'
        }
      });

      if (response.ok) {
        setStatus('Message sent successfully!');
        form.reset();
      } else {
        setStatus('Failed to deliver message.');
      }
    } catch (error) {
      setStatus('Failed to deliver message.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="storytelling-container subpage-layout-adjustment" style={{ minHeight: '90vh', display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', backgroundColor: '#ffffff', overflow: 'hidden', paddingBottom: '40px', boxSizing: 'border-box' }}>
      <section className="narrative-content-section bg-white" style={{ padding: '0', width: '100%', display: 'flex', justifyContent: 'center' }}>
        <div className="story-content-box" style={{ maxWidth: '720px', width: '100%', margin: '-60px auto 0 auto' }}>
          
          <div style={{ marginBottom: '24px' }}>
            <Link href="/contactus" style={{ textDecoration: 'none', color: '#1b5e20', fontSize: '14.5px', fontWeight: '700' }}>
              &larr; Back to Contact Details
            </Link>
          </div>

          <div style={{ border: '1px solid #edf2f7', backgroundColor: '#ffffff', padding: '48px', borderRadius: '24px', boxShadow: '0 10px 30px rgba(0,0,0,0.02)' }}>
            <h2 style={{ fontSize: '32px', color: '#1b5e20', fontWeight: '800', marginBottom: '8px' }}>Send a Message</h2>
            <p style={{ fontSize: '14.5px', color: '#718096', marginBottom: '36px', fontWeight: '500' }}>Fill out your verification requirements to connect with pilot hubs.</p>
            
            <form onSubmit={handleFormspreeSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
              <div>
                <label style={{ display: 'block', fontSize: '14px', fontWeight: '700', marginBottom: '8px', color: '#2d3748' }}>Full Name</label>
                <input required type="text" name="name" style={{ width: '100%', padding: '14px 18px', borderRadius: '12px', border: '1px solid #cbd5e0', fontSize: '15px', outline: 'none', fontFamily: 'inherit', boxSizing: 'border-box' }} />
              </div>
              
              <div>
                <label style={{ display: 'block', fontSize: '14px', fontWeight: '700', marginBottom: '8px', color: '#2d3748' }}>Email Address</label>
                <input required type="email" name="email" style={{ width: '100%', padding: '14px 18px', borderRadius: '12px', border: '1px solid #cbd5e0', fontSize: '15px', outline: 'none', fontFamily: 'inherit', boxSizing: 'border-box' }} />
              </div>
              
              <div>
                <label style={{ display: 'block', fontSize: '14px', fontWeight: '700', marginBottom: '8px', color: '#2d3748' }}>Your Message</label>
                <textarea required name="message" rows={5} style={{ width: '100%', padding: '14px 18px', borderRadius: '12px', border: '1px solid #cbd5e0', fontSize: '15px', outline: 'none', resize: 'none', fontFamily: 'inherit', boxSizing: 'border-box' }} placeholder="Type your message here..."></textarea>
              </div>

              {status && (
                <p style={{ fontSize: '14.5px', fontWeight: '700', color: '#1b5e20', textAlign: 'center', marginTop: '4px' }}>
                  {status}
                </p>
              )}

              <div style={{ textAlign: 'center', marginTop: '8px' }}>
                <button 
                  type="submit" 
                  disabled={loading}
                  style={{ 
                    cursor: 'pointer',
                    border: 'none',
                    backgroundColor: '#1b5e20',
                    color: '#ffffff',
                    padding: '14px 48px',
                    borderRadius: '30px',
                    fontSize: '15px',
                    fontWeight: '700',
                    boxShadow: '0 4px 12px rgba(27, 94, 32, 0.15)',
                    transition: 'background-color 0.15s ease',
                    opacity: loading ? 0.5 : 1
                  }}
                  onMouseEnter={(e) => (e.currentTarget.style.backgroundColor = '#113f14')}
                  onMouseLeave={(e) => (e.currentTarget.style.backgroundColor = '#1b5e20')}
                >
                  Submit Message
                </button>
              </div>
            </form>
          </div>

        </div>
      </section>
    </main>
  );
}
