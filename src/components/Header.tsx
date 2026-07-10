import { useEffect, useState } from 'react';

const links = [
  { label: 'Integrate', href: '#integrate' },
  { label: 'Automate', href: '#automate' },
  { label: 'Measure', href: '#measure' },
];

export default function Header() {
  const [open, setOpen] = useState(false);

  useEffect(() => {
    document.body.classList.toggle('menu-open', open);
    return () => document.body.classList.remove('menu-open');
  }, [open]);

  return (
    <header className="site-header">
      <a className="brand" href="#top" aria-label="Wilde Systems home">
        <span className="brand-mark"><img src="/images/wilde-mark.png" alt="" /></span>
        <span className="brand-divider" aria-hidden="true" />
        <span className="brand-name">Wilde Systems</span>
      </a>

      <button className="menu-button" type="button" aria-expanded={open} aria-controls="primary-nav" onClick={() => setOpen(!open)}>
        <span>{open ? 'Close' : 'Menu'}</span><i aria-hidden="true" />
      </button>

      <nav className={open ? 'primary-nav is-open' : 'primary-nav'} id="primary-nav" aria-label="Primary navigation">
        {links.map((link) => (
          <a key={link.href} href={link.href} onClick={() => setOpen(false)}>{link.label}</a>
        ))}
      </nav>
    </header>
  );
}
