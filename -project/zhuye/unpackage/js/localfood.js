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

const foodData = [
  {
    image: "../img2/lizhi.jpg",
    title: "增城挂绿荔枝（广东广州增城）",
    description:
      "<p>仅产于广东增城核心产区，母树稀少，移植别处风味完全退化。果肉细嫩清甜、香气独特，是岭南珍稀果品，常作为节庆贡品与宴席珍味，承载岭南风物民俗印记。</p>",
  },
  {
    image: "../img2/shizi.jpg",
    title: "富平尖柿（陕西渭南富平）",
    description:
      "<p>为富平地区独有柿种，别处难以种植结果。果肉饱满、糖分高，是制作富平柿饼的唯一原料，经当地霜降气候自然挂霜流心，是北方秋收与年节饮食的重要风物。</p>",
  },
  {
    image: "../img2/junzi.jpg",
    title: "雅江松茸（四川甘孜雅江）",
    description:
      "<p>仅生长于川西高原松栎混交林，对海拔、土壤、共生环境要求极高，无法人工培育。香气浓郁、口感细嫩，是藏区与西南山林饮食文化的顶级珍馐，极具非遗食材价值。</p>",
  },
];

function renderFoodCards() {
  let html = "";
  foodData.forEach((item) => {
    html += `
        <div class="food-card">
            <div class="food-image">
                <img src="${item.image}" alt="${item.title}" />
            </div>
            <div class="food-info">
                <h2 class="food-title">${item.title}</h2>
                <div class="food-description">
                    ${item.description}
                </div>
            </div>
        </div>
    `;
  });
  contentSection.innerHTML = html;
}

document.addEventListener("DOMContentLoaded", function () {
  renderFoodCards();
});
