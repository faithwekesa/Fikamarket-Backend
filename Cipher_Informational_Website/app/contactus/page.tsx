'use client';

import React from 'react';
import Link from 'next/link';

export default function ContactUs() {
  return (
    <main className="storytelling-container subpage-layout-adjustment" style={{ paddingTop: '10px', minHeight: '85vh', display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center' }}>
      <section className="narrative-content-section bg-white" style={{ padding: '0 0 40px 0', width: '100%', display: 'flex', justifyContent: 'center' }}>
        <div className="story-content-box" style={{ marginTop: '0' }}>
          
          <h1 className="boxed-title-center" style={{ fontSize: '46px', marginBottom: '50px', color: '#1b5e20', fontWeight: '800', textAlign: 'center' }}>Contact FikaMarket</h1>

          <div className="process-flow-grid-3" style={{ marginBottom: '60px' }}>
            <div className="process-flow-column" style={{ background: '#f8fafc', padding: '48px 32px' }}>
              <div style={{ color: '#1b5e20', fontSize: '48px', marginBottom: '16px' }}>📞</div>
              <h3>Call Us</h3>
              <p style={{ fontSize: '18px', color: '#000000', fontWeight: '700', marginBottom: '8px' }}>+260 97 123 4567</p>
              <p style={{ color: '#718096', fontWeight: '400' }}>Mon - Fri: 8am - 5pm</p>
            </div>

            <div className="process-flow-column" style={{ background: '#f8fafc', padding: '48px 32px' }}>
              <div style={{ color: '#1b5e20', fontSize: '48px', marginBottom: '16px' }}>✉️</div>
              <h3>Email Us</h3>
              <p style={{ fontSize: '16.5px', color: '#1b5e20', fontWeight: '700', wordBreak: 'break-all', marginBottom: '8px' }}>info@fikamarket.com</p>
              <p style={{ color: '#718096', fontWeight: '400' }}>We reply within 24hrs</p>
            </div>

            <div className="process-flow-column" style={{ background: '#f8fafc', padding: '48px 32px' }}>
              <div style={{ color: '#1b5e20', fontSize: '48px', marginBottom: '16px' }}>📍</div>
              <h3>Visit Us</h3>
              <p style={{ fontSize: '17px', color: '#000000', fontWeight: '700', marginBottom: '4px' }}>Chipata, Eastern Province</p>
              <p style={{ color: '#718096', fontWeight: '400' }}>Zambia</p>
            </div>
          </div>

          <div style={{ width: '100%', maxWidth: '840px', backgroundColor: 'rgba(27, 94, 32, 0.06)', border: '1px solid rgba(27, 94, 32, 0.15)', borderRadius: '50px', padding: '14px 32px', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '20px', margin: '0 auto', flexWrap: 'wrap', textAlign: 'center' }}>
            <span style={{ fontSize: '16px', color: '#1b5e20', fontWeight: '700' }}>Or send us a message</span>
            <Link href="/contactus/form" style={{ display: 'inline-block', backgroundColor: '#1b5e20', color: '#ffffff', padding: '10px 24px', borderRadius: '30px', fontSize: '14.5px', fontWeight: '700', textDecoration: 'none', boxShadow: '0 4px 12px rgba(27, 94, 32, 0.15)' }}>Contact Form &rarr;</Link>
          </div>

        </div>
      </section>
    </main>
  );
}
