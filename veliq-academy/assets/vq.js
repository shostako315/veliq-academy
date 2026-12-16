/* スマホのメニュー（Finance と同じ動き） */
(function(){var b=document.getElementById("navBurger"),m=document.getElementById("navMenu");if(!b||!m)return;
function set(o){b.setAttribute("aria-expanded",o?"true":"false");m.classList.toggle("open",o);document.documentElement.style.overflow=o?"hidden":""}
b.addEventListener("click",function(){set(b.getAttribute("aria-expanded")!=="true")});
m.addEventListener("click",function(e){if(e.target.closest("a"))set(false)});
document.addEventListener("keydown",function(e){if(e.key==="Escape")set(false)});
})();
/* 図（題名の上の画像など）が読めなかったら figure ごと隠す（CSP で onerror 属性は使えないのでここで） */
(function(){function hide(img){var f=img.closest("figure");(f||img).style.display="none"}
document.querySelectorAll("figure img").forEach(function(img){if(img.complete&&img.naturalWidth===0)hide(img);else img.addEventListener("error",function(){hide(img)})});
})();

// 目次から、たたんだ小見出し（作曲家の主な作品）へ飛ぶときは開く
(function(){function o(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var e=document.getElementById(h);var d=e&&e.closest&&e.closest("details");if(d&&!d.open){d.open=true;e.scrollIntoView();}}addEventListener("hashchange",o);if(document.readyState!=="loading")o();else addEventListener("DOMContentLoaded",o);})();
