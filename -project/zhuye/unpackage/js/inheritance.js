const hamburger = document.getElementById("hamburger");
const mobileNav = document.getElementById("mobileNav");
const overlay = document.getElementById("overlay");
const navItems = document.querySelectorAll(".nav-item");

hamburger.addEventListener("click", function (e) {
  e.stopPropagation();
  hamburger.classList.toggle("active");
  mobileNav.classList.toggle("active");
  overlay.classList.toggle("active");
  document.body.style.overflow = mobileNav.classList.contains("active")
    ? "hidden"
    : "";
});

overlay.addEventListener("click", function () {
  closeMenu();
});

navItems.forEach(function (item) {
  item.addEventListener("click", function () {
    if (window.innerWidth <= 768) {
      closeMenu();
    }
  });
});

function closeMenu() {
  hamburger.classList.remove("active");
  mobileNav.classList.remove("active");
  overlay.classList.remove("active");
  document.body.style.overflow = "";
}

window.addEventListener("resize", function () {
  if (window.innerWidth > 768) {
    closeMenu();
  }
});

let touchStartX = 0;
let touchEndX = 0;

mobileNav.addEventListener(
  "touchstart",
  function (e) {
    touchStartX = e.changedTouches[0].screenX;
  },
  { passive: true },
);

mobileNav.addEventListener(
  "touchend",
  function (e) {
    touchEndX = e.changedTouches[0].screenX;
    handleSwipe();
  },
  { passive: true },
);

function handleSwipe() {
  const swipeDistance = touchStartX - touchEndX;
  if (swipeDistance > 50) {
    closeMenu();
  }
}

mobileNav.addEventListener(
  "touchmove",
  function (e) {
    e.stopPropagation();
  },
  { passive: true },
);

const contentSection = document.getElementById("contentSection");

const inheritanceData = [
  {
    image: "../img2/h1.png",
    title: "黄东华与黄孝廉父子的坚守与传承",
    description:
      "<p>在福建邵武和平古镇青石板铺就的古巷深处，藏着一门不用石膏、不用盐卤，仅靠陈浆 “游” 出来的百年绝技 —— 和平游浆豆腐制作工艺。这项始于清代、传承近两百年的非遗技艺，如今由第七代传人黄孝廉、第八代传人黄东华父子接力守护，他们以坚守与创新，让一块豆腐的文脉，在闽北山水间代代流淌。</p>",
  },
  {
    image: "../img2/h2.png",
    title: "手艺的传承：守手艺，拓新生",
    description:
      "<p>黄东华是黄孝廉的儿子，第八代传承人、80 后非遗传承人。年轻时他也曾外出打拼，不想守着又苦又累、收入微薄的豆腐坊。直到 2008 年，看着父亲日渐苍老、手艺面临失传，古镇旅游兴起却留不住老味道，他毅然返乡，接过父亲手中的木瓢，从头学起。</p>",
  },
  {
    image: "../img2/h3.png",
    title: "一块豆腐，守的是文脉与乡愁",
    description: [
      "<p>从黄孝廉的 “守”，到黄东华的 “创”，两代人用不同的方式，守护着同一份传承。黄孝廉守的是古法本真、匠人初心，确保每一块豆腐都有百年前的味道；黄东华拓的是传承路径、文化价值，让老手艺融入当代生活、走进更多人心里。</p>",
      "<p>如今，每天清晨，和平古镇的 “豆神豆腐坊” 依旧热气蒸腾、豆香满巷。黄孝廉坐在灶边，看着儿子游浆、点花，偶尔指点一句；黄东华握着木瓢，稳稳游动，眼神里是父亲当年的专注。一块和平豆腐，藏着两百年的匠心、闽北的山水、古镇的烟火，更藏着非遗传承最动人的模样 —— 守正而不守旧，创新而不忘本。<p/>",
    ],
  },
  {
    image: "../img2/h4.png",
    title: "守艺半世纪，守住古法根脉",
    description: [],
  },
];

function renderInheritanceCards() {
  let html = "";
  inheritanceData.forEach((item) => {
    html += `
        <div class="inheritance-card">
            <div class="inheritance-image">
                <img src="${item.image}" alt="${item.title}" />
            </div>
            <div class="inheritance-info">
                <h2 class="inheritance-title">${item.title}</h2>
                <div class="inheritance-description">
                    ${item.description}
                </div>
            </div>
        </div>
    `;
  });
  contentSection.innerHTML = html;
}

document.addEventListener("DOMContentLoaded", function () {
  renderInheritanceCards();
});
