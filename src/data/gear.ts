/**
 * Amazon 聯盟選物資料（選購文章的商品卡）。商品取自 pregnancy 站 src/data/gear.ts，那邊 2026-12-05 逐筆開頁核對過。
 *
 * 規則（違反會被 Amazon 關帳號，改這個檔之前先看）：
 * - 不寫價格，只標預算帶；不用 Amazon 的商品圖。
 * - 連結一律用 amazonUrl() 產生，直接指向 amazon.com 並帶 tag，不走站內轉址或短網址。
 * - blurb 只寫「適合誰、為什麼選它」，不寫實測說法。PDF 裡不放聯盟連結。
 */
export const AMAZON_TAG = "babychp-20";
export const AMAZON_DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases.";
export const amazonUrl = (asin: string) => `https://www.amazon.com/dp/${asin}?tag=${AMAZON_TAG}`;

export type Category = "sleep" | "feeding" | "monitors" | "travel" | "for-mom" | "bath-care";
export type Budget = "under-25" | "under-50" | "under-100" | "over-100";
export interface GearItem { asin: string; name: string; blurb: string; category: Category; budget: Budget }

export const BUDGET_LABEL: Record<Budget, string> = {
  "under-25": "Under $25", "under-50": "Under $50", "under-100": "Under $100", "over-100": "Over $100",
};

export const GEAR: GearItem[] = [
  { asin: "B00LFP61PW", name: "Graco Benton 5-in-1 Convertible Crib", blurb: "A full-size crib that converts to a toddler bed, daybed, and full bed. A solid mid-priced crib that grows with your child.", category: "sleep", budget: "over-100" },
  { asin: "B09WF3CNGS", name: "HALO BassiNest Swivel Sleeper 3.0", blurb: "A bedside bassinet that swivels over your mattress and has a wall that lowers. Popular after a C-section, when bending is hard.", category: "sleep", budget: "over-100" },
  { asin: "B07FK7BG98", name: "Skip Hop Moby 3-Stage Bath Tub", blurb: "A mesh sling holds a newborn, then moves and comes out as baby grows. One tub from the first bath to sitting up.", category: "bath-care", budget: "under-50" },
  { asin: "B008VWVS14", name: "Angelcare Baby Bath Support", blurb: "A mesh seat that cradles a newborn in the tub or sink and drains fast. For the months before baby can sit up.", category: "bath-care", budget: "under-25" },
  { asin: "B08FF4GV5C", name: "Infant Optics DXR-8 PRO Video Baby Monitor (No WiFi)", blurb: "A 5-inch closed-system monitor with pan, tilt, zoom, and background-noise reduction. For parents who want a dedicated screen and no app.", category: "monitors", budget: "over-100" },
  { asin: "B0B316NPZ6", name: "HelloBaby HB30 Video Baby Monitor", blurb: "A closed-system video monitor with a compact screen, night vision, and two-way talk. The low-cost way to get video without WiFi.", category: "monitors", budget: "under-50" },
  { asin: "B00JEV5UI8", name: "VTech DM111 Audio Baby Monitor", blurb: "Audio only, DECT 6.0, no WiFi and no app. The budget pick for small homes and for parents who just want to hear the baby.", category: "monitors", budget: "under-25" },
  { asin: "B00HD0ELFK", name: "Yogasleep Dohm Classic White Noise Machine", blurb: "A real fan inside makes a steady whoosh with no looping track. For light sleepers of any age.", category: "sleep", budget: "under-100" },
  { asin: "B00A2JBMRE", name: "Homedics SoundSleep White Noise Machine", blurb: "A small, simple sound machine with a handful of sounds and a timer. Compact enough to travel with.", category: "sleep", budget: "under-50" },
  { asin: "B0F7C6XJ3P", name: "Hatch Baby Sound Machine & Night Light", blurb: "Sound machine and night light in one, with routines you set from your phone. For parents who want one bedside device instead of two.", category: "sleep", budget: "under-100" },
  { asin: "B00DBKFFJM", name: "Spectra S1 Plus Electric Breast Pump", blurb: "A quiet double electric pump with a rechargeable battery, so you are not tied to an outlet. A long-time favorite for daily pumping.", category: "feeding", budget: "over-100" },
  { asin: "B0006HBS1M", name: "Medela Harmony Manual Breast Pump", blurb: "A hand pump with a swivel handle and two-phase expression. For occasional pumping or as a backup in the diaper bag.", category: "feeding", budget: "under-50" },
  { asin: "B07CWK4S5W", name: "Haakaa Silicone Manual Breast Pump", blurb: "A one-piece silicone collector that catches letdown from the other side while you nurse. An easy way to start a small freezer stash.", category: "feeding", budget: "under-25" },
  { asin: "B07Y5TWJRX", name: "Graco Modes Pramette Travel System", blurb: "A stroller that converts from pram to toddler seat, sold with a SnugRide infant car seat that clicks in. One purchase covers birth onward.", category: "travel", budget: "over-100" },
  { asin: "B08VPVLF95", name: "Chicco Bravo 3-in-1 Trio Travel System", blurb: "Pairs the KeyFit 30 infant seat with a one-hand-fold stroller that also works as a bare car-seat frame. A step up in fit and finish.", category: "travel", budget: "over-100" },
  { asin: "B00FZP3E8A", name: "Baby Trend Expedition Jogger Stroller", blurb: "A three-wheel jogger with bicycle tires and a locking front wheel. The budget choice for running paths and rough sidewalks.", category: "travel", budget: "over-100" },
  { asin: "B09LKZFKGD", name: "Chicco KeyFit 30 ClearTex Infant Car Seat", blurb: "Known for a base that is easy to install correctly, with fabric made without added flame-retardant chemicals. A common first car seat.", category: "travel", budget: "over-100" },
  { asin: "B07CVCHKTT", name: "Graco SnugRide SnugLock LX Infant Car Seat", blurb: "The SnugLock arm tightens the base in one motion, with seat belt or LATCH. Clicks into Graco strollers.", category: "travel", budget: "over-100" },
  { asin: "B0B6LRBX5D", name: "Baby Trend EZ-Lift Plus Infant Car Seat", blurb: "A lightweight rear-facing infant car seat. The budget way to have a seat ready for the ride home.", category: "travel", budget: "over-100" },
  { asin: "B07C3SWZXK", name: "RUVALINO Diaper Bag Backpack", blurb: "A roomy backpack with insulated bottle pockets and a changing pad. Works as the baby's hospital bag and keeps working afterward.", category: "travel", budget: "under-50" },
  { asin: "B0731TBBWF", name: "Skip Hop Forma Diaper Bag Backpack", blurb: "A structured backpack with two packing cubes, so baby clothes and feeding gear stay sorted. A step up in organization.", category: "travel", budget: "under-100" },
  { asin: "B01N34NNJK", name: "Dr. Brown's Options+ Anti-Colic Bottle Gift Set", blurb: "A starter set built around Dr. Brown's vented anti-colic design. Enough bottles to learn what your baby will take.", category: "feeding", budget: "under-50" },
  { asin: "B089QWNQXC", name: "Dr. Brown's All-in-One Bottle Sterilizer and Dryer", blurb: "Steam-sterilizes and dries a full load of bottles and pump parts on the counter. Most useful if you pump or formula-feed daily.", category: "feeding", budget: "under-100" },
];

const byAsin = new Map(GEAR.map((g) => [g.asin, g]));
/** 資料檔裡沒有的 ASIN 會讓 build 失敗，避免放錯連結。 */
export function getGear(asins: string[]): GearItem[] {
  return asins.map((a) => {
    const item = byAsin.get(a);
    if (!item) throw new Error(`gear.ts: unknown ASIN "${a}"`);
    return item;
  });
}
