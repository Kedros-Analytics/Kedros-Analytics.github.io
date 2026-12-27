/*
	Kedros Analytics - engagement layer.
	Sticky navigation, scroll reveal, animated numbers, slide lightbox, back to top.
	No dependencies. Without it, every page still works as a plain static page.
*/
(function () {
	'use strict';

	var root = document.documentElement;
	var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
	var canObserve = 'IntersectionObserver' in window;

	/* Navigation: mobile toggle and current page */
	var nav = document.querySelector('.k-nav');
	if (nav) {
		var toggle = nav.querySelector('.k-nav-toggle');
		if (toggle) {
			toggle.addEventListener('click', function () {
				var open = nav.classList.toggle('is-open');
				toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
			});
			nav.querySelectorAll('.k-nav-links a').forEach(function (a) {
				a.addEventListener('click', function () {
					nav.classList.remove('is-open');
					toggle.setAttribute('aria-expanded', 'false');
				});
			});
		}

		var page = decodeURIComponent(location.pathname.split('/').pop() || 'index.html').toLowerCase();
		nav.querySelectorAll('.k-nav-links a[data-page]').forEach(function (a) {
			var pages = a.getAttribute('data-page').toLowerCase().split(',');
			if (pages.indexOf(page) !== -1) a.classList.add('is-current');
		});
	}

	/* Back to top, and the navigation shadow once the page scrolls */
	var top = document.createElement('a');
	top.className = 'k-top';
	top.href = '#wrapper';
	top.setAttribute('aria-label', 'Back to top');
	top.innerHTML = '&uarr;';
	document.body.appendChild(top);

	var ticking = false;
	function onScroll() {
		var y = window.pageYOffset || root.scrollTop;
		if (nav) nav.classList.toggle('is-scrolled', y > 8);
		top.classList.toggle('is-visible', y > 700);
		ticking = false;
	}
	window.addEventListener('scroll', function () {
		if (!ticking) { ticking = true; window.requestAnimationFrame(onScroll); }
	}, { passive: true });
	onScroll();

	/* Scroll reveal */
	if (canObserve && !reduceMotion) {
		root.classList.add('k-js');

		var selector = [
			'.k-section-head', '.k-about', '.k-card', '.k-testimonial-card', '.k-tool-card',
			'.k-col-head', '.k-example', '.k-stat', '.k-approach-item', '.k-lede-block',
			'.k-partner-card', '.k-person-card', '.k-stats-grid', '.k-cta-band .k-container'
		].join(',');

		var show = function (el) {
			el.classList.add('is-visible');
			// Hand the transition back to the hover styles once the entrance has played.
			window.setTimeout(function () { el.classList.add('is-settled'); }, 1300);
		};

		var revealer = new IntersectionObserver(function (entries) {
			entries.forEach(function (entry) {
				if (!entry.isIntersecting) return;
				show(entry.target);
				revealer.unobserve(entry.target);
			});
		}, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });

		document.querySelectorAll(selector).forEach(function (el) {
			// Stagger siblings that sit in the same grid or list.
			var parent = el.parentElement;
			var index = parent ? Array.prototype.indexOf.call(parent.children, el) : 0;
			var staggered = parent && /k-grid-3|k-stat-grid|k-tool-list|k-approach-list/.test(parent.className);
			el.style.setProperty('--k-delay', (staggered ? Math.min(index, 5) * 0.09 : 0) + 's');
			el.classList.add('k-reveal');
			revealer.observe(el);
		});

		// Never leave on-screen content hidden if the observer misses it.
		window.setTimeout(function () {
			document.querySelectorAll('.k-reveal:not(.is-visible)').forEach(function (el) {
				if (el.getBoundingClientRect().top < window.innerHeight) show(el);
			});
		}, 1500);
	}

	/* Animated numbers: <span data-count="30" data-suffix="+">30+</span> */
	var counters = document.querySelectorAll('[data-count]');
	if (counters.length && canObserve && !reduceMotion) {
		var run = function (el) {
			var target = parseFloat(el.getAttribute('data-count'));
			var prefix = el.getAttribute('data-prefix') || '';
			var suffix = el.getAttribute('data-suffix') || '';
			var duration = 1400;
			var start = null;
			function frame(now) {
				if (start === null) start = now;
				var t = Math.min((now - start) / duration, 1);
				var eased = 1 - Math.pow(1 - t, 3);
				el.textContent = prefix + Math.round(target * eased) + suffix;
				if (t < 1) window.requestAnimationFrame(frame);
			}
			el.textContent = prefix + '0' + suffix;
			window.requestAnimationFrame(frame);
		};
		var counterObserver = new IntersectionObserver(function (entries) {
			entries.forEach(function (entry) {
				if (!entry.isIntersecting) return;
				run(entry.target);
				counterObserver.unobserve(entry.target);
			});
		}, { threshold: 0.6 });
		counters.forEach(function (el) { counterObserver.observe(el); });
	}

	/* Lightbox for slide images on the example pages */
	var slides = document.querySelectorAll('.k-example-media.k-media-img');
	if (slides.length) {
		root.classList.add('k-zoom');
		var box = document.createElement('div');
		box.className = 'k-lightbox';
		box.setAttribute('role', 'dialog');
		box.setAttribute('aria-modal', 'true');
		box.setAttribute('aria-label', 'Slide preview');
		var boxImg = document.createElement('img');
		var boxCaption = document.createElement('p');
		box.appendChild(boxImg);
		box.appendChild(boxCaption);
		document.body.appendChild(box);

		var lastFocus = null;
		var close = function () {
			box.classList.remove('is-open');
			if (lastFocus) lastFocus.focus();
		};
		var open = function (media) {
			var img = media.querySelector('img');
			if (!img) return;
			lastFocus = media;
			boxImg.src = img.currentSrc || img.src;
			boxImg.alt = img.alt || '';
			boxCaption.textContent = img.alt || '';
			box.classList.add('is-open');
		};

		slides.forEach(function (media) {
			media.setAttribute('tabindex', '0');
			media.setAttribute('role', 'button');
			media.setAttribute('aria-label', 'Enlarge slide');
			media.addEventListener('click', function () { open(media); });
			media.addEventListener('keydown', function (e) {
				if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(media); }
			});
		});
		box.addEventListener('click', close);
		document.addEventListener('keydown', function (e) {
			if (e.key === 'Escape' && box.classList.contains('is-open')) close();
		});
	}
})();

// Phones get the vertical TikTok animation; everything else keeps the YouTube link.
if (/iPhone|iPod|Android.*Mobile|Windows Phone/i.test(navigator.userAgent)) {
	document.querySelectorAll('a[data-mobile-href]').forEach(function (link) {
		link.href = link.getAttribute('data-mobile-href');
	});
}
