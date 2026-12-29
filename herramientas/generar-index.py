"""Genera la propuesta de diseño de clinicasmileup.cl (index.html)."""
import io, json, html
from PIL import Image

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/") + "/"
CAL = "https://calendar.app.google/Jmzwz1UeD4T2fn2JA"
WA = "https://wa.me/56956981681"
TEL = "+56 9 5698 1681"
MAIL = "diego@clinicasmileup.cl"
LUN_URL = ("https://www.lun.com/Pages/NewsDetail.aspx?dt=2026-12-20&amp;NewsID=570964&amp;BodyID=0&amp;PaginaId=9"
           "&amp;FileType=Video&amp;strNameFile=09_clinica_dental_movil_smile_up_lun.flv&amp;iMoveScroll=411")

def size(path):
    return Image.open(ROOT + path).size

def img(path, alt, cls="", eager=False, extra=""):
    w, h = size(path)
    lazy = "" if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{path}" width="{w}" height="{h}" alt="{html.escape(alt)}"{lazy}{extra}>'

ICONS = {
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "phone": '<rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/>',
 "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
 "message": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/>',
 "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
 "map": '<path d="M20 10c0 4.99-5.54 10.19-7.4 11.8a1 1 0 0 1-1.2 0C9.54 20.19 4 14.99 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
 "wallet": '<rect width="20" height="12" x="2" y="6" rx="2"/><circle cx="12" cy="12" r="2"/><path d="M6 12h.01M18 12h.01"/>',
 "star": '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/>',
}
def ico(name, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')

FAQ = [
 ("¿Cuánto le cuesta a la empresa?",
  "Nada. La empresa no paga el operativo. Cada colaborador paga el pack preventivo a precio corporativo: $29.990, frente a $50.000–$70.000 en una clínica tradicional, con descuento por planilla en hasta 3 cuotas."),
 ("¿Cuántas personas se atienden por día?",
  "Hasta 20 colaboradores por día, en jornadas AM y PM. Cada atención toma entre 20 y 30 minutos, así que nadie se ausenta de su puesto por más de media hora."),
 ("¿Qué necesita mi empresa para recibir la clínica?",
  "Un estacionamiento de unos 6 metros, un punto eléctrico de 220 V, una persona de contacto interna y apoyo para difundir el operativo. Nosotros llevamos todo lo demás."),
 ("¿Qué tiene que hacer el equipo de RRHH?",
  "Aprobar el beneficio y definir las fechas con nosotros. Te enviamos el material de difusión, cada colaborador reserva su hora online y recibe recordatorios. Un dentista y un coordinador gestionan la agenda y la atención de principio a fin."),
 ("¿Están autorizados por la Seremi de Salud?",
  "Sí. Nuestras clínicas móviles están autorizadas por la Seremi de Salud y cumplen los mismos estándares sanitarios de una clínica tradicional."),
 ("¿Los tratamientos tienen garantía?",
  "Sí. Todos los tratamientos incluyen garantía, y volvemos cada año a tu empresa para hacer seguimiento y nuevas atenciones."),
 ("¿En qué ciudades operan?",
  "Atendemos empresas en todo Chile, sujeto a cotización. Escríbenos con la dirección de tu planta, centro de distribución u oficina y te enviamos una propuesta."),
]

LOGOS = [("tottus", "Tottus"), ("carozzi", "Carozzi"), ("ideal", "Ideal"), ("tresmontes-lucchetti", "Tresmontes Lucchetti"),
         ("dhl", "DHL"), ("saval", "Laboratorio Saval"), ("parque-arauco", "Parque Arauco"), ("rosen", "Rosen"), ("prosegur", "Prosegur")]

jsonld = {
 "@context": "https://schema.org",
 "@graph": [
  {"@type": "Dentist", "@id": "https://clinicasmileup.cl/#business", "name": "Smile Up - Clínica Dental Móvil",
   "legalName": "Smile Up SpA", "alternateName": "Smile Up",
   "description": "Clínica dental móvil autorizada por la Seremi de Salud que lleva atención odontológica preventiva a empresas en todo Chile.",
   "url": "https://clinicasmileup.cl", "image": "https://clinicasmileup.cl/assets/og-image.jpg",
   "logo": "https://clinicasmileup.cl/assets/img/logo-smileup.png", "telephone": "+56956981681", "email": MAIL,
   "foundingDate": "2018",
   "address": {"@type": "PostalAddress", "addressLocality": "Santiago", "addressRegion": "Región Metropolitana", "addressCountry": "CL"},
   "areaServed": {"@type": "Country", "name": "Chile"}, "priceRange": "$",
   "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "18:00"}},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
 ]}

faq_html = "\n".join(f'''      <details>
        <summary>{html.escape(q)}</summary>
        <p>{html.escape(a)}</p>
      </details>''' for q, a in FAQ)
logos_html = "\n".join("      " + img(f"assets/logos-clientes/{f}.webp", alt) for f, alt in LOGOS)

CSS = r"""
:root{
  --cream:#FBF7F3; --cream-2:#F4ECE4; --white:#fff;
  --teal:#17393F; --teal-2:#21474E; --teal-3:#2C5860;
  --coral:#E2694A; --coral-deep:#B9472A; --coral-soft:#F8E4DA;
  --ink:#17393F; --text:#3C565C; --line:#E8DDD3;
  --r:18px;
}
*{margin:0;padding:0;box-sizing:border-box}
[hidden]{display:none !important}
html{scroll-behavior:smooth}
body{font-family:'Hanken Grotesk',system-ui,sans-serif;background:var(--cream);color:var(--ink);line-height:1.55;-webkit-font-smoothing:antialiased;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}
a{color:inherit;text-decoration:none}
.wrap{max-width:1240px;margin:0 auto;padding:0 32px}
h1,h2,h3{letter-spacing:-.02em;line-height:1.08;font-weight:800}
h2{font-size:clamp(32px,4vw,50px)}
.lead{font-size:19px;color:var(--text);max-width:620px}
.ico{width:22px;height:22px;flex-shrink:0}
section{padding:112px 0}
.sec-head{max-width:720px;margin-bottom:56px}
.sec-head p{margin-top:16px}
.skip{position:absolute;left:-999px}.skip:focus{left:16px;top:16px;background:#fff;padding:8px 14px;z-index:300;border-radius:8px}
:focus-visible{outline:3px solid var(--coral);outline-offset:3px}

/* Botones */
.btn{display:inline-flex;align-items:center;gap:10px;font:inherit;font-weight:700;font-size:16px;padding:15px 26px;border-radius:12px;border:0;cursor:pointer;transition:background .2s,transform .2s}
.btn .ico{width:18px;height:18px}
.btn-coral{background:var(--coral-deep);color:#fff}
.btn-coral:hover{background:#9E3920;transform:translateY(-2px)}
.btn-line{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink)}
.btn-line:hover{background:var(--ink);color:#fff}
.btn-light{background:#fff;color:var(--teal)}
.btn-light:hover{background:var(--coral-soft)}

/* Puntos de la van */
.dots{position:absolute;background-image:radial-gradient(circle,var(--coral) 3px,transparent 3.5px);background-size:20px 20px;pointer-events:none}

/* Nav */
.nav{position:sticky;top:0;z-index:100;background:rgba(251,247,243,.96);border-bottom:1px solid transparent;transition:border-color .2s}
.nav.scrolled{border-bottom-color:var(--line)}
.nav-in{display:flex;align-items:center;justify-content:space-between;height:78px}
.nav-logo img{height:50px;width:auto}
.nav-links{display:flex;align-items:center;gap:30px;font-weight:600;font-size:15px}
.nav-links a:not(.btn):hover{color:var(--coral-deep)}
.nav-links .btn{padding:11px 20px;font-size:15px}

/* Hero */
.hero{padding:56px 0 0;position:relative}
.hero-grid{display:grid;grid-template-columns:1.05fr 1fr;gap:64px;align-items:center}
.hero-kicker{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:14px;color:var(--teal-3);margin-bottom:22px}
.hero-kicker .ico{width:18px;height:18px;color:var(--coral-deep)}
.hero h1{font-size:clamp(46px,6vw,84px);line-height:.98;margin-bottom:26px}
.hero h1 span{color:var(--coral-deep)}
.hero .lead{margin-bottom:34px}
.hero-ctas{display:flex;gap:14px;flex-wrap:wrap}
.hero-media{position:relative}
.hero-media .foto{border-radius:28px;overflow:hidden;aspect-ratio:4/4.3;position:relative;z-index:1}
.hero-media .foto img{width:100%;height:100%;object-fit:cover;object-position:60% center}
.hero-media .dots{width:220px;height:220px;right:-40px;top:-36px;opacity:.55}
.hero-prensa{position:absolute;z-index:2;left:-32px;bottom:36px;background:#fff;border-radius:14px;padding:14px 18px;box-shadow:0 18px 40px rgba(23,57,63,.16);display:flex;align-items:center;gap:12px;max-width:270px}
.hero-prensa small{display:block;font-size:12px;color:var(--text)}
.hero-prensa strong{font-size:15px}
.hero-prensa .ico{color:var(--coral-deep);width:26px;height:26px}
.cifras{display:grid;grid-template-columns:repeat(4,1fr);margin-top:72px;border-top:1px solid var(--line)}
.cifra{padding:30px 24px 0 0}
.cifra strong{display:block;font-size:clamp(34px,3.6vw,48px);font-weight:800;line-height:1;color:var(--teal);letter-spacing:-.03em}
.cifra span{display:block;margin-top:8px;color:var(--text);font-size:15px}
.cifras-nota{grid-column:1/-1;font-size:13px;color:var(--text);padding-top:18px}

/* Logos */
.logos{padding:72px 0 88px}
.logos p{font-weight:700;font-size:15px;color:var(--text);margin-bottom:28px}
.logos-row{display:grid;grid-template-columns:repeat(9,1fr);gap:28px;align-items:center}
.logos-row img{height:64px;width:auto;margin:0 auto;object-fit:contain;filter:grayscale(1) contrast(1.1);opacity:.6;transition:opacity .2s,filter .2s}
.logos-row img:hover{filter:none;opacity:1}

/* Problema */
.problema{background:var(--teal);color:#fff;position:relative;overflow:hidden}
.problema .dots{width:340px;height:260px;left:-60px;bottom:-60px;opacity:.18}
.problema .wrap,.cotizar .wrap{position:relative;z-index:1}
.problema h2{max-width:760px}
.problema .lead{color:rgba(255,255,255,.78)}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:56px 0 64px}
.stat{background:var(--teal-2);border-radius:var(--r);padding:28px}
.stat strong{display:block;font-size:46px;font-weight:800;line-height:1;color:#FFB8A3;letter-spacing:-.03em}
.stat p{margin:12px 0 14px;font-size:16px;color:#fff}
.stat small{font-size:13px;color:rgba(255,255,255,.62)}
.versus{display:grid;grid-template-columns:1fr auto 1fr;align-items:stretch;gap:20px}
.vs-card{border-radius:var(--r);padding:32px}
.vs-card.malo{background:var(--teal-2)}
.vs-card.bueno{background:#fff;color:var(--ink)}
.vs-card h3{font-size:16px;font-weight:700;opacity:.8;margin-bottom:10px}
.vs-card .big{font-size:56px;font-weight:800;letter-spacing:-.03em;line-height:1}
.vs-card .big small{font-size:20px;font-weight:600;opacity:.7;margin-left:6px;letter-spacing:0}
.vs-card.bueno .big{color:var(--coral-deep)}
.vs-card ul{list-style:none;margin-top:20px;display:grid;gap:10px;font-size:16px}
.vs-card li{display:flex;gap:10px;align-items:center}
.vs-card.malo li{color:rgba(255,255,255,.8)}
.vs-card li .n{width:24px;height:24px;border-radius:50%;background:rgba(255,255,255,.12);font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center}
.vs-card.bueno li .ico{width:20px;height:20px;color:var(--coral-deep)}
.vs-mid{align-self:center;font-weight:800;font-size:18px;width:56px;height:56px;border-radius:50%;background:var(--coral);color:#fff;display:flex;align-items:center;justify-content:center}

/* Cómo funciona */
.pasos{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;counter-reset:paso}
.paso{border-top:3px solid var(--line);padding-top:24px;position:relative}
.paso::before{counter-increment:paso;content:counter(paso);display:block;font-size:56px;font-weight:800;line-height:1;color:#EFC3B3;margin-bottom:18px}
.paso::after{content:"";position:absolute;top:-3px;left:0;width:56px;height:3px;background:var(--coral)}
.paso h3{font-size:22px;margin-bottom:8px}
.paso p{color:var(--text);font-size:16px}
.como-bottom{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:64px;align-items:stretch}
.como-foto{border-radius:var(--r);overflow:hidden;min-height:360px}
.como-foto img{width:100%;height:100%;object-fit:cover}
.incluye{display:grid;gap:16px;align-content:start}
.feat{display:flex;gap:16px;background:#fff;border-radius:var(--r);padding:22px}
.feat .ico{width:44px;height:44px;padding:11px;border-radius:12px;background:var(--coral-soft);color:var(--coral-deep)}
.feat h3{font-size:18px;margin-bottom:2px}
.feat p{color:var(--text);font-size:15px}
.necesitamos{background:var(--cream-2);border-radius:var(--r);padding:24px}
.necesitamos h3{font-size:16px;margin-bottom:12px}
.necesitamos ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px 20px;font-size:15px;color:var(--text)}
.necesitamos li{display:flex;gap:8px;align-items:center}
.necesitamos li::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--coral);flex-shrink:0}

/* Pack */
.pack{background:var(--white)}
.pack-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:start}
.modelo{display:grid;gap:36px}
.modelo h3{font-size:15px;font-weight:700;color:var(--coral-deep);margin-bottom:14px}
.modelo-items{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.mi{background:var(--cream);border-radius:14px;padding:20px}
.mi strong{display:block;font-size:17px;margin-bottom:4px}
.mi span{font-size:15px;color:var(--text)}
.precio{background:var(--teal);color:#fff;border-radius:24px;padding:36px;position:relative;overflow:hidden}
.precio .dots{width:180px;height:140px;right:-30px;top:-30px;opacity:.25}
.precio-top{display:flex;justify-content:space-between;align-items:center;gap:12px;position:relative}
.precio-top span{font-weight:700;font-size:15px;color:rgba(255,255,255,.8)}
.badge{background:var(--coral);color:#fff;font-weight:700;font-size:13px;padding:6px 12px;border-radius:100px;white-space:nowrap}
.precio .monto{font-size:clamp(56px,6vw,76px);font-weight:800;letter-spacing:-.04em;line-height:1;margin:18px 0 8px}
.precio .mercado{color:rgba(255,255,255,.75);font-size:16px}
.precio ul{list-style:none;margin:26px 0;display:grid;gap:12px;font-size:16px}
.precio li{display:flex;gap:10px;align-items:center}
.precio li .ico{width:20px;height:20px;color:#FFB8A3}
.precio .extra{font-size:14px;color:rgba(255,255,255,.75);border-top:1px solid rgba(255,255,255,.15);padding-top:18px}
.precio .cero{margin-top:20px;background:var(--teal-2);border-radius:12px;padding:14px 16px;font-weight:700;color:#FFB8A3;display:flex;gap:10px;align-items:center}

/* Calculadora */
.calc-box{display:grid;grid-template-columns:1fr 1.1fr;border-radius:24px;overflow:hidden;background:#fff}
.calc-form{padding:40px;display:grid;gap:20px}
.calc-form label{display:grid;gap:8px;font-size:15px;font-weight:600;color:var(--text)}
input,select,textarea{font:inherit;color:var(--ink);background:#fff;border:1.5px solid var(--line);border-radius:10px;padding:12px 14px;width:100%}
.calc-form input{font-size:20px;font-weight:700}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--coral-deep);box-shadow:0 0 0 3px var(--coral-soft)}
.calc-res{background:var(--coral-soft);padding:40px;display:flex;flex-direction:column;gap:22px}
.calc-res span{display:block;font-size:15px;color:var(--text);margin-bottom:4px}
.calc-res .num{font-size:clamp(40px,4.4vw,58px);font-weight:800;letter-spacing:-.03em;line-height:1;color:var(--teal)}
.calc-res .ahorro{border-top:1px solid #EFCDBF;padding-top:20px}
.calc-res .ahorro strong{font-size:24px;font-weight:800;color:var(--coral-deep)}
.calc-res .btn{align-self:flex-start}
.calc-res small{font-size:13px;color:var(--text)}

/* Clínica */
.galeria{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:260px 260px;gap:14px}
.galeria figure{border-radius:var(--r);overflow:hidden;position:relative}
.galeria figure:first-child{grid-row:1/3}
.galeria img{width:100%;height:100%;object-fit:cover}
.galeria figcaption{position:absolute;left:12px;bottom:12px;background:rgba(255,255,255,.95);font-size:13px;font-weight:700;padding:5px 12px;border-radius:100px}
.cobertura{display:flex;gap:14px;align-items:center;margin-top:28px;font-size:17px;color:var(--text)}
.cobertura .ico{color:var(--coral-deep)}

/* Testimonio */
.testimonio{background:var(--coral-soft)}
.testimonio figure{max-width:900px;margin:0 auto;text-align:center}
.testimonio blockquote{font-size:clamp(21px,2.3vw,28px);line-height:1.45;font-weight:500;color:var(--teal)}
.testimonio blockquote::before{content:"“";display:block;font-size:80px;line-height:.6;color:var(--coral);margin-bottom:18px;font-weight:800}
.testimonio figcaption{display:flex;justify-content:center;align-items:center;gap:16px;margin-top:32px;text-align:left}
.testimonio figcaption img{height:54px;width:auto}
.testimonio figcaption strong{display:block;font-size:17px}
.testimonio figcaption span{color:var(--text);font-size:15px}

/* Prensa */
.prensa-card{display:grid;grid-template-columns:1.1fr 1fr;background:#fff;border-radius:24px;overflow:hidden}
.prensa-img{background:#fff;border-right:1px solid var(--line)}
.prensa-img img{width:100%;height:100%;object-fit:cover;object-position:top left}
.prensa-body{padding:44px;display:flex;flex-direction:column;gap:18px}
.prensa-meta{font-size:14px;font-weight:700;color:var(--coral-deep)}
.prensa-body h3{font-size:28px;line-height:1.15}
.prensa-quote{font-size:20px;font-weight:600;color:var(--teal-3);border-left:3px solid var(--coral);padding-left:16px}
.prensa-quote small{display:block;font-size:14px;font-weight:500;color:var(--text);margin-top:6px}
.prensa-body .btn{align-self:flex-start;margin-top:auto}
.prensa-pie{display:flex;justify-content:space-between;flex-wrap:wrap;gap:16px;margin-top:24px;font-size:15px;color:var(--text)}
.prensa-pie a{font-weight:700;color:var(--ink);border-bottom:2px solid var(--coral)}

/* FAQ */
.faq-grid{display:grid;grid-template-columns:.8fr 1.2fr;gap:56px;align-items:start}
.faq details{border-bottom:1px solid var(--line);padding:22px 0}
.faq details:first-child{border-top:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;font-size:19px;font-weight:700}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-size:26px;line-height:1;color:var(--coral-deep);transition:transform .2s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq details p{margin-top:10px;color:var(--text);font-size:16px;max-width:640px}

/* Cotizar */
.cotizar{background:var(--teal);color:#fff;position:relative;overflow:hidden}
.cotizar .dots{width:300px;height:240px;right:-40px;top:-40px;opacity:.2}
.cotizar-grid{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start;position:relative}
.cotizar h2{font-size:clamp(36px,4.4vw,56px)}
.cotizar .lead{color:rgba(255,255,255,.8);margin:18px 0 32px}
.contactos{display:grid;gap:12px}
.contacto{display:flex;align-items:center;gap:16px;background:var(--teal-2);border-radius:14px;padding:18px 20px;transition:background .2s}
.contacto:hover{background:var(--teal-3)}
.contacto .ico{width:24px;height:24px;color:#FFB8A3}
.contacto strong{display:block}
.contacto span{font-size:14px;color:rgba(255,255,255,.72)}
.firma{margin-top:28px;font-size:15px;color:rgba(255,255,255,.75)}
.firma strong{color:#fff}
.form{background:#fff;color:var(--ink);border-radius:24px;padding:36px;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.form h3{grid-column:1/-1;font-size:26px;margin-bottom:4px}
.form label{display:grid;gap:6px;font-size:14px;font-weight:600;color:var(--text)}
.form .full{grid-column:1/-1}
.form textarea{min-height:90px;resize:vertical}
.form .btn{grid-column:1/-1;justify-content:center;margin-top:6px}
.form-mail{grid-column:1/-1;background:none;border:0;font:inherit;font-size:15px;color:var(--text);text-decoration:underline;cursor:pointer}
.form-nota{grid-column:1/-1;font-size:13px;color:var(--text);text-align:center}

/* Blog */
.blog-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.post{background:#fff;border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;transition:transform .2s}
.post:hover{transform:translateY(-4px)}
.post img{aspect-ratio:16/10;object-fit:cover;width:100%}
.post div{padding:24px;display:flex;flex-direction:column;gap:10px;flex:1}
.post small{font-weight:700;color:var(--coral-deep);font-size:13px}
.post h3{font-size:20px;line-height:1.25}
.post p{color:var(--text);font-size:15px}
.post em{font-style:normal;font-weight:700;margin-top:auto;font-size:15px}

/* Footer */
footer{background:#0F2A2F;color:rgba(255,255,255,.72);padding:64px 0 28px;font-size:15px}
.foot-grid{display:grid;grid-template-columns:1.6fr 1fr 1fr 1fr;gap:40px;padding-bottom:36px;border-bottom:1px solid rgba(255,255,255,.1)}
.foot-grid img{height:44px;width:auto;filter:brightness(0) invert(1);margin-bottom:16px}
.foot-grid h4{color:#fff;font-size:16px;margin-bottom:14px}
.foot-grid a{display:block;margin-bottom:8px}
.foot-grid a:hover{color:#FFB8A3}
.foot-bottom{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;padding-top:22px;font-size:14px}

.wa{position:fixed;right:22px;bottom:22px;width:58px;height:58px;border-radius:50%;background:#25D366;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(0,0,0,.2);z-index:90}
.wa svg{width:30px;height:30px;fill:#fff}

@media (max-width:1024px){
  section{padding:80px 0}
  .nav-links a:not(.btn){display:none}
  .hero-grid,.pack-grid,.faq-grid,.cotizar-grid,.como-bottom,.calc-box,.prensa-card{grid-template-columns:1fr}
  .hero-media{order:-1}
  .hero-media .foto{aspect-ratio:16/11}
  .hero-prensa{left:16px;bottom:16px}
  .stats,.pasos{grid-template-columns:1fr 1fr}
  .logos-row{grid-template-columns:repeat(5,1fr)}
  .versus{grid-template-columns:1fr}
  .vs-mid{justify-self:center}
  .vs-card .big small{display:block;margin:8px 0 0;font-size:18px}
  .modelo-items{grid-template-columns:1fr}
  .galeria{grid-template-columns:1fr 1fr;grid-template-rows:auto}
  .galeria figure{aspect-ratio:4/3}
  .galeria figure:first-child{grid-row:auto;grid-column:1/-1}
  .blog-grid{grid-template-columns:1fr}
  .prensa-img{border-right:0;border-bottom:1px solid var(--line);aspect-ratio:1200/744}
  .foot-grid{grid-template-columns:1fr 1fr}
}
@media (max-width:640px){
  .wrap{padding:0 20px}
  .cifras{grid-template-columns:1fr 1fr}
  .stats,.pasos{grid-template-columns:1fr}
  .logos-row{grid-template-columns:repeat(3,1fr)}
  .necesitamos ul{grid-template-columns:1fr}
  .form{grid-template-columns:1fr;padding:24px}
  .calc-form,.calc-res,.prensa-body{padding:26px}
  .hero-prensa{position:static;margin-top:14px;max-width:none;box-shadow:none}
  .foot-grid{grid-template-columns:1fr}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none !important}}
"""

PAGE = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Smile Up · Un dentista en tu empresa | Clínica dental móvil para empresas en Chile</title>
<meta name="description" content="Llevamos una clínica dental móvil autorizada por la Seremi de Salud a tu empresa, en todo Chile. Atención preventiva de 20 a 30 minutos, hasta 20 colaboradores por día. Sin costo para la empresa.">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://clinicasmileup.cl">
<meta property="og:type" content="website">
<meta property="og:url" content="https://clinicasmileup.cl">
<meta property="og:title" content="Smile Up · Un dentista en tu empresa">
<meta property="og:description" content="Clínica dental móvil autorizada por la Seremi de Salud. Atención preventiva en tu empresa, en todo Chile y sin costo para el empleador.">
<meta property="og:locale" content="es_CL">
<meta property="og:site_name" content="Smile Up">
<meta property="og:image" content="https://clinicasmileup.cl/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://clinicasmileup.cl/assets/og-image.jpg">
<script type="application/ld+json">
{json.dumps(jsonld, ensure_ascii=False, indent=1)}
</script>
<link rel="preload" as="image" href="assets/img/operativo-industrial-grande.webp" fetchpriority="high">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>

<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a href="#" class="nav-logo" aria-label="Smile Up, inicio">{img("assets/img/logo-smileup.webp", "Smile Up · Atención dental móvil", eager=True)}</a>
    <nav class="nav-links" aria-label="Principal">
      <a href="#como">Cómo funciona</a>
      <a href="#pack">Pack y precio</a>
      <a href="#calculadora">Calculadora</a>
      <a href="#prensa">Prensa</a>
      <a href="#preguntas">Preguntas</a>
      <a href="#cotizar" class="btn btn-coral">Pedir cotización</a>
    </nav>
  </div>
</header>

<main id="main">

<!-- HERO -->
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <div class="hero-kicker">{ico("shield")} Clínica dental móvil autorizada por la Seremi de Salud</div>
        <h1>Un dentista<br><span>en tu empresa.</span></h1>
        <p class="lead">Llevamos la clínica al estacionamiento de tu empresa, en cualquier lugar de Chile. Tu equipo se atiende en 20 a 30 minutos y vuelve a su puesto. Para la empresa no tiene costo.</p>
        <div class="hero-ctas">
          <a href="#cotizar" class="btn btn-coral">Pedir cotización {ico("arrow")}</a>
          <a href="{CAL}" target="_blank" rel="noopener" class="btn btn-line">Agendar reunión</a>
        </div>
      </div>
      <div class="hero-media">
        <div class="dots"></div>
        <div class="foto">{img("assets/img/operativo-industrial-grande.webp", "Clínica dental móvil Smile Up atendiendo en una planta industrial", eager=True, extra=' fetchpriority="high"')}</div>
        <a class="hero-prensa" href="#prensa">{ico("doc")}<span><small>Nos vieron en</small><strong>Las Últimas Noticias</strong></span></a>
      </div>
    </div>
    <div class="cifras">
      <div class="cifra"><strong>+11.000</strong><span>atenciones realizadas</span></div>
      <div class="cifra"><strong>+100</strong><span>empresas atendidas</span></div>
      <div class="cifra"><strong>8 años</strong><span>llevando odontología a las empresas</span></div>
      <div class="cifra"><strong>97</strong><span>NPS de nuestros pacientes</span></div>
      <p class="cifras-nota">Cifras a diciembre de 2026.</p>
    </div>
  </div>
</section>

<!-- CLIENTES -->
<div class="logos" id="clientes">
  <div class="wrap">
    <p>Empresas que ya llevaron Smile Up a su gente</p>
    <div class="logos-row">
{logos_html}
    </div>
  </div>
</div>

<!-- PROBLEMA -->
<section class="problema" id="problema">
  <div class="dots"></div>
  <div class="wrap">
    <div class="sec-head">
      <h2>La salud bucal en Chile se posterga hasta que duele.</h2>
      <p class="lead">No es falta de interés. No hay tiempo en horario laboral, la atención privada es cara y la pública tiene meses de espera.</p>
    </div>
    <div class="stats">
      <div class="stat"><strong>99%</strong><p>de los adultos de 35 a 44 años ha tenido caries</p><small>MINSAL · Encuesta Nacional de Salud</small></div>
      <div class="stat"><strong>488 mil</strong><p>personas esperan atención odontológica en salud pública</p><small>MINSAL · Glosa 06, dic. 2025</small></div>
      <div class="stat"><strong>226 días</strong><p>de espera (mediana) por una consulta odontológica</p><small>MINSAL · Glosa 06, dic. 2025</small></div>
      <div class="stat"><strong>62%</strong><p>califica su salud bucal como regular, mala o muy mala</p><small>Odontología UAndes, 2023</small></div>
    </div>
    <div class="versus">
      <div class="vs-card malo">
        <h3>Ir al dentista tradicional</h3>
        <div class="big">4–5<small>horas fuera del trabajo</small></div>
        <ul><li><span class="n">1</span>Pedir permiso</li><li><span class="n">2</span>Traslado ida y vuelta</li><li><span class="n">3</span>Sala de espera</li><li><span class="n">4</span>Atención</li><li><span class="n">5</span>Regreso al puesto</li></ul>
      </div>
      <div class="vs-mid">vs</div>
      <div class="vs-card bueno">
        <h3>Smile Up en tu empresa</h3>
        <div class="big">20–30<small>minutos sin salir</small></div>
        <ul><li>{ico("check")}Reserva online en 1 minuto</li><li>{ico("check")}Recordatorio automático</li><li>{ico("check")}Atención en el estacionamiento</li><li>{ico("check")}De vuelta a su puesto</li></ul>
      </div>
    </div>
  </div>
</section>

<!-- CÓMO FUNCIONA -->
<section id="como">
  <div class="wrap">
    <div class="sec-head">
      <h2>Simple para RRHH. Sin fricciones para tu equipo.</h2>
      <p class="lead">Nosotros coordinamos todo. Tu empresa solo aprueba el beneficio y nos ayuda a difundirlo.</p>
    </div>
    <div class="pasos">
      <div class="paso"><h3>Aprobación</h3><p>RRHH aprueba el beneficio y definimos juntos las fechas.</p></div>
      <div class="paso"><h3>Difusión</h3><p>Te enviamos el material y cada colaborador reserva su hora online.</p></div>
      <div class="paso"><h3>Operativo</h3><p>La clínica llega y atiende en jornadas AM y PM, sin interrumpir la operación.</p></div>
      <div class="paso"><h3>Seguimiento</h3><p>Tratamientos con garantía. Volvemos cada año a tu empresa.</p></div>
    </div>
    <div class="como-bottom">
      <div class="como-foto">{img("assets/img/interior-grande.webp", "Colaborador atendiéndose en el sillón dental de la clínica móvil")}</div>
      <div class="incluye">
        <div class="feat">{ico("shield")}<div><h3>Autorizada por la Seremi de Salud</h3><p>Los mismos estándares sanitarios de una clínica tradicional.</p></div></div>
        <div class="feat">{ico("users")}<div><h3>Dentista + coordinador</h3><p>Gestionan la agenda y la atención de principio a fin.</p></div></div>
        <div class="feat">{ico("clock")}<div><h3>Hasta 20 atenciones por día</h3><p>De 20 a 30 minutos cada una, en jornadas AM y PM.</p></div></div>
        <div class="feat">{ico("phone")}<div><h3>Reserva online</h3><p>Cada colaborador elige su hora y recibe recordatorios.</p></div></div>
        <div class="necesitamos">
          <h3>Lo que necesitamos de tu empresa</h3>
          <ul><li>Estacionamiento de ~6 m</li><li>Punto eléctrico 220 V</li><li>Un contacto interno</li><li>Apoyo en la difusión</li></ul>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- PACK Y MODELO -->
<section class="pack" id="pack">
  <div class="wrap">
    <div class="sec-head">
      <h2>Sin costo para la empresa. Precio preferencial para el equipo.</h2>
    </div>
    <div class="pack-grid">
      <div class="modelo">
        <div>
          <h3>Para la empresa</h3>
          <div class="modelo-items">
            <div class="mi"><strong>Costo cero</strong><span>La empresa no paga el operativo.</span></div>
            <div class="mi"><strong>Cero ausencias</strong><span>Nadie sale de la empresa para atenderse.</span></div>
            <div class="mi"><strong>Beneficio visible</strong><span>Un beneficio concreto que el equipo usa y valora.</span></div>
          </div>
        </div>
        <div>
          <h3>Para el colaborador</h3>
          <div class="modelo-items">
            <div class="mi"><strong>Precio preferencial</strong><span>Bajo el valor de mercado de una clínica tradicional.</span></div>
            <div class="mi"><strong>Pago por planilla</strong><span>Descuento en hasta 3 cuotas, sin trámites.</span></div>
            <div class="mi"><strong>Plan de tratamiento</strong><span>Diagnóstico y valores preferenciales para continuar.</span></div>
          </div>
        </div>
      </div>
      <div class="precio">
        <div class="dots"></div>
        <div class="precio-top"><span>Pack preventivo · por colaborador</span><span class="badge">Hasta 3 cuotas</span></div>
        <div class="monto">$29.990</div>
        <div class="mercado">Valor de mercado: $50.000–$70.000</div>
        <ul>
          <li>{ico("check")}Diagnóstico completo</li>
          <li>{ico("check")}Destartraje + profilaxis</li>
          <li>{ico("check")}Fluoración</li>
          <li>{ico("check")}Kit de higiene (cepillo + pasta)</li>
          <li>{ico("check")}Plan de tratamiento con valores preferenciales</li>
        </ul>
        <p class="extra">También tratamos caries, ponemos sellantes y hacemos blanqueamiento dental.</p>
        <div class="cero">{ico("shield")} Sin costo para la empresa</div>
      </div>
    </div>
  </div>
</section>

<!-- CALCULADORA -->
<section id="calculadora">
  <div class="wrap">
    <div class="sec-head">
      <h2>¿Cuántas horas le cuestan hoy a tu empresa las idas al dentista?</h2>
      <p class="lead">Ingresa los datos de tu equipo y calcula lo que se va en permisos, traslados y salas de espera.</p>
    </div>
    <div class="calc-box">
      <form class="calc-form" onsubmit="return false">
        <label>Número de colaboradores<input type="number" id="c-n" min="1" step="1" value="200" inputmode="numeric"></label>
        <label>Sueldo líquido promedio (CLP)<input type="number" id="c-s" min="0" step="10000" value="700000" inputmode="numeric"></label>
        <label>Visitas al dentista por persona al año<input type="number" id="c-v" min="1" max="6" step="1" value="2" inputmode="numeric"></label>
        <label>Horas que se pierden por visita<input type="number" id="c-h" min="1" max="10" step="0.5" value="4" inputmode="decimal"></label>
      </form>
      <div class="calc-res" aria-live="polite">
        <div><span>Horas de trabajo perdidas al año</span><div class="num" id="r-horas">1.600</div></div>
        <div><span>Lo que cuestan esas horas en sueldos</span><div class="num" id="r-costo">$7.000.000</div></div>
        <div class="ahorro"><span>Con Smile Up, cada atención toma de 20 a 30 minutos sin salir de la empresa. Recuperas:</span><strong id="r-ahorro">1.400 horas · $6.125.000 al año</strong></div>
        <a href="#cotizar" class="btn btn-coral" id="calc-cta">Cotizar para mi empresa {ico("arrow")}</a>
        <small>Supuestos: valor hora = sueldo líquido ÷ 160 horas al mes; para Smile Up se usan 30 minutos por atención. No incluye licencias médicas por urgencias dentales que se pudieron prevenir.</small>
      </div>
    </div>
  </div>
</section>

<!-- LA CLÍNICA -->
<section class="pack" id="clinica">
  <div class="wrap">
    <div class="sec-head">
      <h2>Una clínica dental completa, en la puerta de tu empresa.</h2>
      <p class="lead">2 clínicas móviles con sillón dental y equipamiento completo. Atendemos plantas, centros de distribución, oficinas y tiendas.</p>
    </div>
    <div class="galeria">
      <figure>{img("assets/img/galeria-planta-ideal.webp", "Clínica móvil Smile Up en la planta de Ideal")}<figcaption>Planta Ideal</figcaption></figure>
      <figure>{img("assets/img/galeria-box-dental.webp", "Box dental dentro de la clínica móvil")}<figcaption>Box dental completo</figcaption></figure>
      <figure>{img("assets/img/galeria-equipo.webp", "Equipo de Smile Up junto a la clínica móvil")}<figcaption>Dentista + coordinador</figcaption></figure>
      <figure>{img("assets/img/galeria-atencion.webp", "Clínica móvil Smile Up en un centro de distribución")}<figcaption>Centro de distribución</figcaption></figure>
      <figure>{img("assets/img/hero-clinica-movil.webp", "Clínica móvil Smile Up frente a un edificio de oficinas")}<figcaption>Oficinas</figcaption></figure>
    </div>
    <p class="cobertura">{ico("map")} Atendemos empresas en todo Chile, sujeto a cotización.</p>
  </div>
</section>

<!-- TESTIMONIO -->
<section class="testimonio" id="testimonios">
  <div class="wrap">
    <figure>
      <blockquote>El servicio entregado durante el operativo dental fue excelente. La experiencia fue muy bien recibida por nuestros colaboradores, quienes quedaron muy satisfechos con la atención. Destacamos especialmente el contacto previo a cada atención, ya que permitió organizar de mejor manera los horarios, cumplir con la programación establecida y asegurar que todos pudieran ser atendidos oportunamente. ¡Agradecemos la excelente disposición, coordinación y calidad del servicio entregado!</blockquote>
      <figcaption>{img("assets/logos-clientes/saval-recortado.webp", "Laboratorio Saval")}<div><strong>Pamela Pereira</strong><span>Encargada de Beneficios · Laboratorio Saval</span></div></figcaption>
    </figure>
  </div>
</section>

<!-- PRENSA -->
<section id="prensa">
  <div class="wrap">
    <div class="sec-head"><h2>Smile Up en los medios</h2></div>
    <article class="prensa-card">
      <div class="prensa-img">{img("assets/prensa/lun-2026-12-20.webp", "Recorte de Las Últimas Noticias: Clínica dental móvil va a las empresas para mejorar la salud bucal de los trabajadores")}</div>
      <div class="prensa-body">
        <div class="prensa-meta">Las Últimas Noticias · Economía · 20 de diciembre de 2026</div>
        <h3>Clínica dental móvil va a las empresas para mejorar la salud bucal de los trabajadores</h3>
        <p class="prensa-quote">“En Chile la salud dental es una deuda pendiente.”<small>Diego Torres, gerente general de Smile Up</small></p>
        <a href="{LUN_URL}" target="_blank" rel="noopener" class="btn btn-line">Ver la nota {ico("arrow")}</a>
      </div>
    </article>
    <div class="prensa-pie">
      <span>¿Eres periodista? Te contamos la historia y coordinamos una visita a la clínica móvil.</span>
      <span><a href="mailto:{MAIL}?subject=Prensa%20Smile%20Up">{MAIL}</a> · <a href="assets/prensa/smileup-kit-prensa.zip" download>Descargar kit de prensa</a></span>
    </div>
  </div>
</section>

<!-- PREGUNTAS FRECUENTES (mantener igual al JSON-LD del head; ambos salen de la misma lista) -->
<section class="pack faq" id="preguntas">
  <div class="wrap faq-grid">
    <div class="sec-head"><h2>Preguntas frecuentes</h2><p class="lead">¿Tienes otra duda? Escríbenos por WhatsApp o pide una reunión.</p></div>
    <div>
{faq_html}
    </div>
  </div>
</section>

<!-- COTIZAR -->
<section class="cotizar" id="cotizar">
  <div class="dots"></div>
  <div class="wrap cotizar-grid">
    <div>
      <h2>¿Llevamos la clínica a tu empresa?</h2>
      <p class="lead">Cuéntanos de tu empresa y te enviamos una propuesta con fechas, qué incluye y cómo se adapta a tu equipo. Sin compromiso.</p>
      <div class="contactos">
        <a class="contacto" href="{CAL}" target="_blank" rel="noopener">{ico("calendar")}<div><strong>Agendar reunión</strong><span>30 minutos, sin compromiso</span></div></a>
        <a class="contacto" href="{WA}" target="_blank" rel="noopener">{ico("message")}<div><strong>WhatsApp directo</strong><span>{TEL}</span></div></a>
        <a class="contacto" href="assets/smileup-brochure.pdf" download="Smile Up - Beneficio dental corporativo.pdf">{ico("download")}<div><strong>Descargar brochure</strong><span>PDF con el pack, el precio y cómo funciona</span></div></a>
      </div>
      <p class="firma"><strong>Diego Torres Aguirre</strong> · Director Comercial · {MAIL}</p>
    </div>
    <form class="form" id="cotiza">
      <h3>Pide tu cotización</h3>
      <label>Nombre<input name="nombre" required autocomplete="name"></label>
      <label>Empresa<input name="empresa" required autocomplete="organization"></label>
      <label>Cargo<input name="cargo" autocomplete="organization-title"></label>
      <label>Teléfono<input name="telefono" type="tel" autocomplete="tel"></label>
      <label class="full">Correo<input name="correo" type="email" required autocomplete="email"></label>
      <label>Colaboradores
        <select name="tamano" id="f-tam" required>
          <option value="">Elige un rango</option>
          <option>Menos de 50</option><option>50 a 199</option><option>200 a 499</option><option>500 a 999</option><option>1.000 o más</option>
        </select></label>
      <label>Comuna o ciudad<input name="comuna" required></label>
      <label class="full">Mensaje (opcional)<textarea name="mensaje" placeholder="Turnos, número de sedes, fechas que te acomodan…"></textarea></label>
      <button type="submit" class="btn btn-coral">Enviar por WhatsApp</button>
      <button type="button" class="form-mail" id="cotiza-mail">o enviar por correo</button>
      <p class="form-nota">Se abre WhatsApp o tu correo con los datos listos para enviar. No guardamos nada en esta página.</p>
    </form>
  </div>
</section>

<!-- BLOG -->
<section id="blog">
  <div class="wrap">
    <div class="sec-head"><h2>Guías para RRHH</h2><p class="lead">Para tomar mejores decisiones sobre el bienestar de tu equipo.</p></div>
    <div class="blog-grid">
      <a class="post" href="/blog/costo-ausentismo-dental-empresas.html">{img("assets/img/galeria-operacion-industrial.webp", "")}<div><small>Ausentismo laboral · 7 min</small><h3>¿Cuánto le cuesta a tu empresa ignorar la salud dental de sus colaboradores?</h3><p>Una cita al dentista tradicional significa 4 a 5 horas perdidas. Multiplicado por todo tu equipo, el número es brutal.</p><em>Leer artículo →</em></div></a>
      <a class="post" href="/blog/beneficios-salud-corporativos-2026.html">{img("assets/img/galeria-interior.webp", "")}<div><small>Beneficios corporativos · 8 min</small><h3>Cómo elegir beneficios de salud para tu equipo en 2026 (y que realmente se usen)</h3><p>El 77% de los trabajadores chilenos cree que los beneficios de su empresa necesitan mejoras.</p><em>Leer artículo →</em></div></a>
      <a class="post" href="/blog/salud-dental-preventiva-empresas.html">{img("assets/img/galeria-box-dental.webp", "")}<div><small>Salud dental en la empresa · 10 min</small><h3>Salud dental preventiva en la empresa: la guía completa para RRHH</h3><p>Qué incluir en un programa corporativo, cómo comunicarlo y cómo medirlo.</p><em>Leer artículo →</em></div></a>
    </div>
  </div>
</section>

</main>

<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>{img("assets/img/logo-smileup.webp", "Smile Up")}<p>Clínica dental móvil autorizada por la Seremi de Salud. Un dentista en tu empresa, en todo Chile.</p></div>
      <div><h4>Smile Up</h4><a href="#como">Cómo funciona</a><a href="#pack">Pack y precio</a><a href="#calculadora">Calculadora de ahorro</a><a href="#clinica">La clínica</a><a href="#preguntas">Preguntas frecuentes</a></div>
      <div><h4>Recursos</h4><a href="#blog">Guías para RRHH</a><a href="#prensa">Prensa</a><a href="assets/prensa/smileup-kit-prensa.zip" download>Kit de prensa</a><a href="assets/smileup-brochure.pdf" download="Smile Up - Beneficio dental corporativo.pdf">Brochure</a></div>
      <div><h4>Contacto</h4><a href="mailto:{MAIL}">{MAIL}</a><a href="tel:+56956981681">{TEL}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a href="#cotizar">Pedir cotización</a></div>
    </div>
    <div class="foot-bottom"><span>© 2026 Smile Up SpA · Clínica dental móvil</span><span>Hecho en Chile</span></div>
  </div>
</footer>

<a href="{WA}" class="wa" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.21-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.08-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.83 9.83 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89a11.82 11.82 0 0 0-3.48-8.41"/></svg></a>

<script>
(function(){{
  const $ = id => document.getElementById(id);
  const nav = $('nav');
  addEventListener('scroll', () => nav.classList.toggle('scrolled', scrollY > 10), {{passive:true}});

  /* Calculadora */
  const num = n => Math.round(n).toLocaleString('es-CL');
  const clp = n => '$' + num(n);
  const ids = ['c-n','c-s','c-v','c-h'];
  function calcular(){{
    const [n,s,v,h] = ids.map(id => Math.max(0, parseFloat($(id).value) || 0));
    const vh = s / 160, horas = n * v * h, rec = Math.max(0, horas - n * v * 0.5);
    $('r-horas').textContent = num(horas);
    $('r-costo').textContent = clp(horas * vh);
    $('r-ahorro').textContent = num(rec) + ' horas · ' + clp(rec * vh) + ' al año';
  }}
  ids.forEach(id => $(id).addEventListener('input', calcular)); calcular();
  $('calc-cta').addEventListener('click', () => {{
    const n = parseFloat($('c-n').value) || 0;
    $('f-tam').value = n < 50 ? 'Menos de 50' : n < 200 ? '50 a 199' : n < 500 ? '200 a 499' : n < 1000 ? '500 a 999' : '1.000 o más';
  }});

  /* Cotización → WhatsApp o correo */
  const f = $('cotiza');
  const campos = [['nombre','Nombre'],['empresa','Empresa'],['cargo','Cargo'],['correo','Correo'],['telefono','Teléfono'],['tamano','Colaboradores'],['comuna','Comuna o ciudad'],['mensaje','Mensaje']];
  const texto = () => {{
    const d = new FormData(f);
    return 'Hola Diego, quiero cotizar Smile Up para mi empresa.\\n\\n' + campos.filter(([k]) => (d.get(k)||'').trim()).map(([k,l]) => l + ': ' + d.get(k).trim()).join('\\n');
  }};
  f.addEventListener('submit', e => {{ e.preventDefault(); window.open('{WA}?text=' + encodeURIComponent(texto()), '_blank', 'noopener'); }});
  $('cotiza-mail').addEventListener('click', () => {{
    if (!f.reportValidity()) return;
    location.href = 'mailto:{MAIL}?subject=' + encodeURIComponent('Cotización Smile Up · ' + (new FormData(f).get('empresa') || '')) + '&body=' + encodeURIComponent(texto());
  }});
}})();
</script>
</body>
</html>
"""

io.open(ROOT + "index.html", "w", encoding="utf-8", newline="\r\n").write(PAGE)
print("ok", len(PAGE.encode()) // 1024, "KB")
