/* ============================================
   POSITIVUS — DIGITAL MARKETING AGENCY
   script.js
   ============================================ */

(function () {
  'use strict';

  /* ============================
     BACKEND API (FastAPI)
     Works in BOTH places automatically:
       • Running locally (localhost / 127.0.0.1) -> uses the local backend.
       • Deployed (e.g. on Vercel)               -> uses the Hugging Face backend.
     No need to edit this when switching between local and live.
     ============================ */
  var LOCAL_API    = 'http://127.0.0.1:8000';                     // local dev backend
  var DEPLOYED_API = 'https://sahirahmed814-positivus.hf.space';  // Hugging Face backend

  var host = window.location.hostname;
  var isLocal = (host === 'localhost' || host === '127.0.0.1' || host === '');
  var API_BASE = isLocal ? LOCAL_API : DEPLOYED_API;

  /* ============================
     NAVBAR — scroll shadow + active link
     ============================ */
  const navbar = document.getElementById('navbar');

  window.addEventListener('scroll', function () {
    if (window.scrollY > 10) {
      navbar.classList.add('scrolled');
    } else {
      navbar.classList.remove('scrolled');
    }
    updateActiveLink();
  }, { passive: true });

  /* Active nav link on scroll (desktop + mobile menus) */
  const navAnchors = document.querySelectorAll('.nav-links a[href^="#"], .mobile-nav a[href^="#"]');
  const sections   = document.querySelectorAll('main section[id], main [id]');

  function setActive(id) {
    navAnchors.forEach(function (a) {
      const href = a.getAttribute('href').replace('#', '');
      a.classList.toggle('active', href === id && id !== '');
    });
  }

  function updateActiveLink() {
    const scrollY = window.scrollY + 130;
    let current = '';

    sections.forEach(function (sec) {
      if (sec.offsetTop <= scrollY) {
        current = sec.id;
      }
    });

    setActive(current);
  }

  /* Click also marks the link active immediately */
  navAnchors.forEach(function (a) {
    a.addEventListener('click', function () {
      const id = a.getAttribute('href').replace('#', '');
      if (id) setActive(id);
    });
  });

  updateActiveLink();

  /* ============================
     HAMBURGER MENU
     ============================ */
  var hamburger  = document.getElementById('hamburger');
  var mobileNav  = document.getElementById('mobileNav');
  var mobileClose = document.getElementById('mobileClose');

  function openMenu() {
    mobileNav.classList.add('open');
    hamburger.classList.add('open');
    hamburger.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  }

  function closeMenu() {
    mobileNav.classList.remove('open');
    hamburger.classList.remove('open');
    hamburger.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }

  if (hamburger) {
    hamburger.addEventListener('click', function () {
      if (mobileNav.classList.contains('open')) {
        closeMenu();
      } else {
        openMenu();
      }
    });
  }

  if (mobileClose) {
    mobileClose.addEventListener('click', closeMenu);
  }

  /* Close mobile menu on any link click */
  var mobileLinks = document.querySelectorAll('.mobile-nav a');
  mobileLinks.forEach(function (link) {
    link.addEventListener('click', closeMenu);
  });

  /* Close on Escape key */
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && mobileNav.classList.contains('open')) {
      closeMenu();
    }
  });

  /* ============================
     ACCORDION — Working Process
     ============================ */
  var accHeads = document.querySelectorAll('.acc-head');

  accHeads.forEach(function (head) {
    head.addEventListener('click', function () {
      var wasActive = head.classList.contains('active');
      var icon      = head.querySelector('.acc-icon');
      var body      = head.nextElementSibling;

      /* Close all */
      accHeads.forEach(function (h) {
        h.classList.remove('active');
        h.setAttribute('aria-expanded', 'false');
        h.nextElementSibling.classList.remove('open');
      });

      /* Open clicked one (if it was closed) */
      if (!wasActive) {
        head.classList.add('active');
        head.setAttribute('aria-expanded', 'true');
        body.classList.add('open');
      }
    });
  });

  /* ============================
     TESTIMONIALS SLIDER
     ============================ */
  (function () {
    var slider     = document.getElementById('tSlider');
    var dotsWrap   = document.getElementById('tDots');
    var prevBtn    = document.getElementById('tPrev');
    var nextBtn    = document.getElementById('tNext');

    if (!slider || !dotsWrap) return;

    var cards      = Array.from(slider.querySelectorAll('.t-card'));
    var total      = cards.length;
    var current    = 0;
    var perView    = 2;
    var autoTimer  = null;

    function getPerView() {
      return window.innerWidth < 1024 ? 1 : 2;
    }

    function maxIndex() {
      return Math.max(0, total - perView);
    }

    function buildDots() {
      dotsWrap.innerHTML = '';
      var count = maxIndex() + 1;
      for (var i = 0; i < count; i++) {
        var dot = document.createElement('button');
        dot.className = 't-dot' + (i === current ? ' on' : '');
        dot.setAttribute('aria-label', 'Go to slide ' + (i + 1));
        (function (idx) {
          dot.addEventListener('click', function () { goTo(idx); });
        }(i));
        dotsWrap.appendChild(dot);
      }
    }

    function setWidths() {
      perView = getPerView();
      var gap = perView === 1 ? 20 : 50;
      var wrapW = slider.parentElement.offsetWidth;

      if (perView === 1) {
        cards.forEach(function (c) {
          c.style.width    = wrapW + 'px';
          c.style.minWidth = wrapW + 'px';
        });
        slider.style.gap = gap + 'px';
      } else {
        var cardW = (wrapW - gap) / 2;
        cards.forEach(function (c) {
          c.style.width    = cardW + 'px';
          c.style.minWidth = cardW + 'px';
        });
        slider.style.gap = gap + 'px';
      }
    }

    function goTo(index) {
      current = Math.max(0, Math.min(index, maxIndex()));

      var gap    = perView === 1 ? 20 : 50;
      var cardW  = cards[0] ? cards[0].offsetWidth : 0;
      var offset = current * (cardW + gap);

      slider.style.transform = 'translateX(-' + offset + 'px)';

      /* Update dots */
      var dots = dotsWrap.querySelectorAll('.t-dot');
      dots.forEach(function (d, i) {
        d.classList.toggle('on', i === current);
      });
    }

    function startAuto() {
      stopAuto();
      autoTimer = setInterval(function () {
        var next = (current + 1) > maxIndex() ? 0 : current + 1;
        goTo(next);
      }, 5000);
    }

    function stopAuto() {
      if (autoTimer) {
        clearInterval(autoTimer);
        autoTimer = null;
      }
    }

    if (prevBtn) prevBtn.addEventListener('click', function () { goTo(current - 1); startAuto(); });
    if (nextBtn) nextBtn.addEventListener('click', function () { goTo(current + 1); startAuto(); });

    /* Touch / swipe support */
    var touchStartX = 0;
    slider.addEventListener('touchstart', function (e) {
      touchStartX = e.changedTouches[0].screenX;
    }, { passive: true });
    slider.addEventListener('touchend', function (e) {
      var diff = touchStartX - e.changedTouches[0].screenX;
      if (Math.abs(diff) > 40) {
        if (diff > 0) goTo(current + 1);
        else          goTo(current - 1);
        startAuto();
      }
    });

    /* Pause on hover */
    slider.parentElement.addEventListener('mouseenter', stopAuto);
    slider.parentElement.addEventListener('mouseleave', startAuto);

    /* Init */
    function init() {
      setWidths();
      buildDots();
      goTo(0);
      startAuto();
    }
    init();

    /* Reinit on resize */
    var resizeTimer;
    window.addEventListener('resize', function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        current = 0;
        init();
      }, 200);
    });
  }());

  /* ============================
     CONTACT FORM  (wired to FastAPI — Project 2)
     ============================ */
  var contactForm = document.getElementById('contactForm');
  if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();

      var emailInput = contactForm.querySelector('#contactEmail');
      var nameInput  = contactForm.querySelector('#contactName');
      var msgInput   = contactForm.querySelector('#contactMessage');
      var typeInput  = contactForm.querySelector('input[name="contactType"]:checked');

      /* Quick client-side check; the backend does the real validation (Pydantic). */
      if (!emailInput || !emailInput.value || emailInput.value.indexOf('@') === -1) {
        emailInput && (emailInput.style.borderColor = '#e74c3c');
        setTimeout(function () { emailInput && (emailInput.style.borderColor = ''); }, 2000);
        return;
      }

      var submitBtn = contactForm.querySelector('.form-submit');
      var originalText = submitBtn.textContent;
      submitBtn.textContent = 'Sending…';
      submitBtn.disabled = true;

      fetch(API_BASE + '/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: nameInput ? nameInput.value : '',
          email: emailInput.value,
          message: msgInput ? msgInput.value : '',
          contactType: typeInput ? typeInput.value : 'sayHi'
        })
      })
        .then(function (res) {
          if (!res.ok) throw new Error('bad-response');
          return res.json();
        })
        .then(function () {
          /* SUCCESS — same look as before, but now it's TRUE */
          submitBtn.textContent = 'Message Sent! ✓';
          submitBtn.style.background = '#B9FF66';
          submitBtn.style.color = '#191A23';
          setTimeout(function () {
            submitBtn.textContent = originalText;
            submitBtn.style.background = '';
            submitBtn.style.color = '';
            submitBtn.disabled = false;
            contactForm.reset();
          }, 3500);
        })
        .catch(function () {
          /* FAILURE — bad data (422) or the server is offline */
          submitBtn.textContent = 'Something went wrong — try again';
          submitBtn.style.background = '#e74c3c';
          submitBtn.style.color = '#fff';
          setTimeout(function () {
            submitBtn.textContent = originalText;
            submitBtn.style.background = '';
            submitBtn.style.color = '';
            submitBtn.disabled = false;
          }, 3000);
        });
    });
  }

  /* ============================
     NEWSLETTER FORM  (wired to FastAPI — Project 2)
     ============================ */
  var subBtn   = document.getElementById('subBtn');
  var subInput = document.getElementById('subInput');
  if (subBtn && subInput) {
    subBtn.addEventListener('click', function () {
      if (!subInput.value || subInput.value.indexOf('@') === -1) {
        subInput.style.borderColor = '#e74c3c';
        setTimeout(function () { subInput.style.borderColor = ''; }, 2000);
        return;
      }

      var orig = subBtn.textContent;
      subBtn.textContent = 'Subscribing…';
      subBtn.disabled = true;

      fetch(API_BASE + '/api/subscribe', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: subInput.value })
      })
        .then(function (res) {
          if (!res.ok) throw new Error('bad-response');
          return res.json();
        })
        .then(function () {
          subBtn.textContent = 'Subscribed ✓';
          subInput.value = '';
          setTimeout(function () {
            subBtn.textContent = orig;
            subBtn.disabled = false;
          }, 3500);
        })
        .catch(function () {
          subInput.style.borderColor = '#e74c3c';
          subBtn.textContent = 'Try again';
          setTimeout(function () {
            subBtn.textContent = orig;
            subBtn.disabled = false;
            subInput.style.borderColor = '';
          }, 3000);
        });
    });
  }

  /* ============================
     SCROLL REVEAL
     ============================ */
  if ('IntersectionObserver' in window) {
    var revealTargets = document.querySelectorAll(
      '.service-card, .team-card, .acc-item, .case-item, .t-card, ' +
      '.hero-content, .hero-visual, .section-intro, .cta-box, .contact-box'
    );
    revealTargets.forEach(function (el) {
      el.classList.add('reveal');
    });

    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -30px 0px' });

    revealTargets.forEach(function (el) {
      revealObserver.observe(el);
    });
  }

}());