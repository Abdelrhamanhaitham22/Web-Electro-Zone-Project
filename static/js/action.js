(function() {
  var revealEls = document.querySelectorAll(".ez-reveal");

  if (revealEls.length === 0) return;

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (reduceMotion) {
    for (var i = 0; i < revealEls.length; i++) {
      revealEls[i].classList.add("ez-reveal-visible");
    }
    return;
  }

  function setupReveal(el) {
    el.classList.add("ez-reveal-hidden");
  }

  function revealElement(el) {
    el.classList.remove("ez-reveal-hidden");
    el.classList.add("ez-reveal-visible");
  }

  for (var j = 0; j < revealEls.length; j++) {
    setupReveal(revealEls[j]);
  }

  if ("IntersectionObserver" in window) {
    var observer = new IntersectionObserver(function(entries) {
      for (var k = 0; k < entries.length; k++) {
        if (entries[k].isIntersecting) {
          revealElement(entries[k].target);
          observer.unobserve(entries[k].target);
        }
      }
    }, { threshold: 0.15 });

    for (var l = 0; l < revealEls.length; l++) {
      observer.observe(revealEls[l]);
    }
  } else {
    for (var m = 0; m < revealEls.length; m++) {
      revealElement(revealEls[m]);
    }
  }
})();