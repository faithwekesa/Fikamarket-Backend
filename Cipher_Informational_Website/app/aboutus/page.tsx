'use client';

import React from 'react';
import Link from 'next/link';
import Image from 'next/image';

export default function AboutUs() {
  const teamMembers = [
    { name: 'Adeline Mugisha', role: 'Platform Operations Director', avatar: '/Ade.png' },
    { name: 'Anualither Uwayo', role: 'Core Tech Infrastructure Lead', avatar: '/anu.png' },
    { name: 'Faith Wekesa', role: 'Platform Communications Lead', avatar: '/faith.png' },
    { name: 'Andikonda Zulu', role: 'Sourcing and Hub Deployment Manager', avatar: '/And.png' }
  ];

  return (
    <main style={{ width: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center', backgroundColor: '#ffffff', paddingBottom: '80px' }}>
      <section style={{ width: '100%', padding: '20px 0', display: 'flex', justifyContent: 'center' }}>
        <div style={{ width: '100%', maxWidth: '1200px', padding: '0 24px', display: 'flex', flexDirection: 'column' }}>
          
          <h1 style={{ fontSize: '42px', marginBottom: '60px', color: '#1b5e20', fontWeight: '800', textAlign: 'center' }}>About FikaMarket</h1>

          <div style={{ display: 'grid', gridTemplateColumns: '1.2fr 0.8fr', gap: '60px', alignItems: 'center', width: '100%', marginBottom: '80px' }}>
            <div style={{ textAlign: 'left' }}>
              <h2 style={{ fontSize: '26px', fontWeight: '800', color: '#1b5e20', marginBottom: '24px' }}>Our Core Vision</h2>
              <p style={{ fontSize: '16px', color: '#000000', textAlign: 'justify', lineHeight: '1.85', marginBottom: '20px', fontWeight: '400' }}>Our ultimate hope is to create a digital infrastructure that places power back into the hands of Zambian smallholders. We aim to drive real financial inclusion by eliminating hidden marketplace blockages, giving farmers direct access to transparent price data that immediately helps increase their household incomes.</p>
              <p style={{ fontSize: '16px', color: '#000000', textAlign: 'justify', lineHeight: '1.85', fontWeight: '400' }}>Through expandable pilot frameworks, we look to scale this local impact across entire agricultural regions. By creating an open, trusted, and verified listing environment, we ensure that buyers secure top-tier, reliable crops while farmers enjoy the financial rewards they truly deserve.</p>
            </div>
            <div style={{ display: 'flex', justifyContent: 'center' }}>
              <div style={{ position: 'relative', width: '100%', height: '340px', borderRadius: '16px', overflow: 'hidden', boxShadow: '0 8px 30px rgba(0,0,0,0.06)' }}>
                <Image src="/farmer2.jpg" alt="Zambian smallholder farmer network networks" fill style={{ objectFit: 'cover' }} />
              </div>
            </div>
          </div>

          <div style={{ width: '100%', maxWidth: '1200px', margin: '0 auto 80px auto', paddingTop: '60px', borderTop: '1px solid #edf2f7' }}>
            <h2 style={{ fontSize: '26px', color: '#1b5e20', fontWeight: '800', marginBottom: '24px', textAlign: 'left' }}>Our Core Mission</h2>
            <p style={{ fontSize: '16px', color: '#000000', textAlign: 'justify', lineHeight: '1.85', fontWeight: '400' }}>Our mission is to dismantle fragmentation in the supply line by building transparent digital bridges directly from rural pilot hubs to agro-processors. By facilitating immediate offer verification and enabling seamless trade executions without intermediaries, we aim to accelerate agricultural growth, secure local supply integrity, and create lasting generational wealth across rural farming communities.</p>
          </div>

          <div style={{ width: '100%', maxWidth: '1200px', margin: '0 auto 80px auto', paddingTop: '60px', borderTop: '1px solid #edf2f7' }}>
            <h2 style={{ fontSize: '26px', color: '#1b5e20', fontWeight: '800', marginBottom: '50px', textAlign: 'center' }}>Meet the Team</h2>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '32px', width: '100%' }}>
              {teamMembers.map((member, i) => (
                <div key={i} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center', padding: '30px 20px', backgroundColor: '#ffffff', borderRadius: '24px', border: '1px solid #edf2f7', boxShadow: '0 10px 30px rgba(27, 94, 32, 0.04)' }}>
                  <div style={{ position: 'relative', width: '120px', height: '120px', borderRadius: '50%', overflow: 'hidden', border: '4px solid #ffffff', boxShadow: '0 6px 20px rgba(27, 94, 32, 0.1)', marginBottom: '18px' }}>
                    <Image src={member.avatar} alt={member.name} fill style={{ objectFit: 'cover' }} />
                  </div>
                  <h3 style={{ fontSize: '18px', fontWeight: '800', color: '#1a202c', marginBottom: '4px' }}>{member.name}</h3>
                  <p style={{ fontSize: '13.5px', color: '#1b5e20', fontWeight: '700' }}>{member.role}</p>
                </div>
              ))}
            </div>
          </div>

          <div style={{ width: '100%', maxWidth: '1150px', backgroundColor: '#1b5e20', borderRadius: '24px', padding: '50px 40px', textAlign: 'center', margin: '60px auto 0 auto', boxShadow: '0 12px 40px rgba(27, 94, 32, 0.15)', boxSizing: 'border-box' }}>
            <h2 style={{ color: '#ffffff', fontSize: '28px', fontWeight: '800', marginBottom: '12px' }}>Ready to explore live pilot hub offerings?</h2>
            <p style={{ color: 'rgba(255, 255, 255, 0.9)', fontSize: '15px', marginBottom: '28px', maxWidth: '600px', margin: '0 auto', lineHeight: '1.6', fontWeight: '400' }}>Browse current wholesale rows, soyabeans, and groundnut inventories across aggregation boards.</p>
            <Link href="/howitworks" style={{ display: 'inline-block', backgroundColor: '#ffffff', color: '#1b5e20', padding: '14px 36px', borderRadius: '30px', fontSize: '15px', fontWeight: '700', textDecoration: 'none', boxShadow: '0 4px 14px rgba(0,0,0,0.08)' }}>See How It Works</Link>
          </div>

        </div>
      </section>
    </main>
  );
}
