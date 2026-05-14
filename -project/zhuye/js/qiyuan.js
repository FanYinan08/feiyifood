// ========== 汉堡菜单 ==========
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

// ========== 触摸滑动关闭菜单 ==========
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

// ========== 详情模态框 ==========
const detailModal = document.getElementById("detailModal");
const modalClose = document.getElementById("modalClose");
const modalTitle = document.getElementById("modalTitle");
const modalBody = document.getElementById("modalBody");
const modalPrev = document.getElementById("modalPrev");
const modalNext = document.getElementById("modalNext");
const modalIndicator = document.getElementById("modalIndicator");
const detailBtns = document.querySelectorAll(".btn");

let currentIndex = 0;
let currentData = [];

const detailData = {
  history: {
    title: "千年传承 · 民族食韵",
    items: [
      {
        image: "../img2/ftq.jpg",
        texts: [
          "<p>历史背景：诞生于清代光绪年间（1876 年），是闽菜的巅峰代表。源自福州聚春园菜馆，由厨师郑春发改良完善。2008 年，其制作技艺被列入国家级非物质文化遗产名录。</p>",
          "<p>背景故事：原名 “福寿全”。相传某次文人墨客品尝此菜，开坛时香气四溢，有秀才即兴赋诗：“坛启荤香飘四邻，佛闻弃禅跳墙来”，“佛跳墙” 因此得名并流传至今。</p>",
        ],
      },
      {
        image: "../img2/lznoodle.jpg",
        texts: [
          "<p>历史背景：起源于清代，由回族人马保子于 1915 年始创。以 “汤镜者清，肉烂者香，面细者精” 的独特风味闻名。2014 年，兰州牛肉面制作技艺被列入国家级非物质文化遗产名录。</p>",
          "<p>背景故事：创始人马保子最初为生计所迫，在家中制售热锅子面（清汤牛肉面），以 “一清（汤清）、二白（萝卜白）、三红（辣子红）、四绿（香菜绿）、五黄（面条黄亮）” 为标准，价廉物美，逐渐风靡全城，成为 “中华第一面”。</p>",
        ],
      },
      {
        image: "../img2/chicken.jpg",
        texts: [
          "<p>历史背景：源于清代康熙年间，产自山东德州。其制作技艺历经 300 余年传承，以 “五香脱骨、肉嫩味纯” 著称，2014 年入选国家级非物质文化遗产名录。</p>",
          "<p>背景故事：据传，清代康熙年间，德州城内一位叫贾健才的掌柜，在煮鸡时因睡着而过火，却意外发现鸡肉酥烂、香气扑鼻，一抖即散骨。这 “无心之失” 造就了 “扒鸡”，后经代代改良，成为享誉全国的名吃。</p>",
        ],
      },
    ],
  },
  skills: {
    title: "民间烟火 · 岁月沉淀",
    items: [
      {
        image: "../img2/ftq.jpg",
        texts: [
          "<p>分料处理：将海参、鲍鱼、鱼翅、花胶、土鸡、排骨等十几种食材，按易熟程度分类，分别通过蒸、煮、炸、炖、煨等方式预处理，去除腥味、锁住鲜味。</p>",
          "<p>分层入坛：选用绍兴酒坛作为容器，将食材按耐煮程度从下到上依次码放，注入熬制了数小时的老鸡汤与上汤，再加入绍兴酒增香。</p>",
          "<p>封坛慢煨：用荷叶、湿黄泥将坛口密封，架于炭火之上，以 “武火烧开、文火慢煨” 的古法，持续煨制数十小时，让食材的味道在坛中交融渗透，最终成就一坛 “荤香四溢、浓郁醇厚” 的传世珍馐。</p>",
        ],
      },
      {
        image: "../img2/duck.jpg",
        texts: [
          "<p>制坯晾坯：选用北京填鸭，宰杀烫毛后打气、开膛、掏内脏、洗膛，再用开水浇烫鸭皮，使其紧绷，接着刷上糖水，在通风处晾干，让鸭皮表面形成一层 “糖壳”。</p>",
          "<p>挂炉烤制：以果木（枣木、梨木）为燃料，炉温升至 230℃左右，将鸭坯挂入炉中，明火直接烤制，通过 “燎烤、焖烤、转烤” 的技法，让鸭皮均匀受热，油脂流出，鸭皮变得金黄酥脆。</p>",
          "<p>片鸭上桌：出炉的烤鸭需在 5 分钟内片制完成，一只鸭子片出 90-108 片，片片带皮，搭配薄饼、葱丝、甜面酱食用，外酥里嫩，带着果木清香。</p>",
        ],
      },
    ],
  },
  culture: {
    title: "世界非遗 · 薪火相传",
    items: [
      {
        image: "../img2/heping.jpg",
        texts: [
          "<p>和平游浆豆腐，是福建邵武和平古镇独有的非遗美食，其制作技艺已被列入省级非物质文化遗产代表性项目，承载着闽北客家先民的农耕智慧与数百年的文化传承。它的诞生，根植于和平古镇“田埂种豆”的传统农耕文明与清冽的山泉水质，先民们为适应山区气候、延长食材保存时间，摸索出了这套完全不依赖石膏、盐卤，仅以陈年酸浆自然点制的古老技艺，这不仅是一种制腐方法，更是农耕社会就地取材、节粮储粮的生存智慧结晶。和平游浆豆腐的传承方式，始终以家族口传心授、师徒手把手教习为主，核心秘诀在于酸浆养护、温度把控与游浆手法，全凭匠人的经验与手感，从石磨慢磨、柴火熬浆，到用木瓢匀速游动让豆浆自然凝结，再到手工压制成型，每一步都坚守古法，拒绝现代添加剂与速成工艺，老艺人更以“做豆腐如做人”的匠德，将“豆净、水清、心正”的准则代代相传。作为古镇活态文化的重要符号，和平豆腐早已融入当地的民俗生活，是节庆宴席、婚丧嫁娶、待客餐桌上不可或缺的菜品，承载着一方水土的节气习俗、家族规矩与邻里人情。如今，和平游浆豆腐的传承者们在坚守传统的同时，也在以多元方式活化非遗：开设技艺传习点、结合乡村旅游推出古法制作体验、开发卤豆腐、油豆腐等衍生产品，让这份带着古镇烟火气的老味道，走出深巷、走向更广阔的市场，既留住了乡愁，也让这份沉淀着岁月底蕴与匠人坚守的舌尖珍品，在新时代焕发着持久的生命力，成为研究闽北饮食史、民俗史与传统手工艺的重要实物见证。</p>",
        ],
      },
    ],
  },
};

function renderModalContent() {
  const item = currentData[currentIndex];
  if (!item) return;

  let html = `
        <div class="modal-image">
            <img src="${item.image}" alt="详情图片" />
        </div>
        <div class="modal-text">
    `;

  item.texts.forEach((text) => {
    html += text;
  });

  html += "</div>";
  modalBody.innerHTML = html;

  modalIndicator.textContent = `${currentIndex + 1} / ${currentData.length}`;
  modalPrev.style.display = currentData.length > 1 ? "block" : "none";
  modalNext.style.display = currentData.length > 1 ? "block" : "none";
}

function openModal(type) {
  const data = detailData[type];
  if (data) {
    currentData = data.items;
    currentIndex = 0;
    modalTitle.textContent = data.title;
    renderModalContent();
    detailModal.classList.add("active");
    document.body.style.overflow = "hidden";
  }
}

function closeModal() {
  detailModal.classList.remove("active");
  document.body.style.overflow = "";
}

function prevItem() {
  if (currentIndex > 0) {
    currentIndex--;
    renderModalContent();
  }
}

function nextItem() {
  if (currentIndex < currentData.length - 1) {
    currentIndex++;
    renderModalContent();
  }
}

detailBtns.forEach(function (btn) {
  btn.addEventListener("click", function (e) {
    e.preventDefault();
    const type = this.getAttribute("data-type");
    openModal(type);
  });
});

modalClose.addEventListener("click", closeModal);
modalPrev.addEventListener("click", prevItem);
modalNext.addEventListener("click", nextItem);

detailModal.addEventListener("click", function (e) {
  if (e.target === detailModal) {
    closeModal();
  }
});

document.addEventListener("keydown", function (e) {
  if (e.key === "Escape" && detailModal.classList.contains("active")) {
    closeModal();
  }
  if (detailModal.classList.contains("active")) {
    if (e.key === "ArrowLeft") {
      prevItem();
    }
    if (e.key === "ArrowRight") {
      nextItem();
    }
  }
});
