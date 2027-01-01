import { useState } from "react";

// Every row is stated on the AAP page "Amount and Schedule of Baby Formula Feedings" (HealthyChildren.org).
const AGE_DATA = [
  { label: "First week", minAge: -1, maxAge: -1, perFeed: "no more than about 1-2 oz (30-60 ml)", how: "On demand, whenever baby shows hunger" },
  { label: "End of the first month", minAge: 1, maxAge: 2, perFeed: "at least 3-4 oz (up to 120 ml)", how: "About every 3 to 4 hours" },
  { label: "By 6 months", minAge: 6, maxAge: 7, perFeed: "6-8 oz (180-240 ml)", how: "4 or 5 feedings in 24 hours" },
];

export default function BottleCalculator() {
  const [ageMonths, setAgeMonths] = useState(3);
  const [weight, setWeight] = useState("12");
  const [unit, setUnit] = useState("lbs");
  const [feedType, setFeedType] = useState("formula");
  const [showTable, setShowTable] = useState(false);

  const weightNum = parseFloat(weight) || 0;
  const weightLbs = unit === "kg" ? weightNum * 2.205 : weightNum;

  // Standard: 2.5 oz per pound per day
  const totalDailyOz = Math.round(weightLbs * 2.5 * 10) / 10;
  const totalDailyMl = Math.round(totalDailyOz * 29.5735);

  // Feeds per day by age
  let feedsPerDay;
  if (ageMonths < 1) feedsPerDay = 10;
  else if (ageMonths < 2) feedsPerDay = 8;
  else if (ageMonths < 4) feedsPerDay = 7;
  else if (ageMonths < 6) feedsPerDay = 6;
  else if (ageMonths < 9) feedsPerDay = 5;
  else feedsPerDay = 4;

  // Cap at about 32 oz per day (AAP)
  const cappedDailyOz = Math.min(totalDailyOz, 32);

  const ozPerBottle = Math.round((cappedDailyOz / feedsPerDay) * 10) / 10;
  const mlPerBottle = Math.round(ozPerBottle * 29.5735);
  const intervalHrs = Math.round((24 / feedsPerDay) * 10) / 10;

  return (
    <div className="card">
      {/* Feed type toggle */}
      <div className="flex gap-2 p-1 bg-blue-50 rounded-full mb-6">
        {["formula", "breastmilk"].map((t) => (
          <button
            key={t}
            type="button"
            onClick={() => setFeedType(t)}
            className={`flex-1 px-4 py-2 text-sm font-semibold rounded-full transition capitalize ${
              feedType === t ? "bg-[#3B82F6] text-white" : "text-[#9CA3AF]"
            }`}
          >
            {t === "formula" ? "Formula" : "Breast Milk"}
          </button>
        ))}
      </div>

      {/* Inputs */}
      <div className="grid gap-4 sm:grid-cols-2 mb-6">
        <div>
          <label className="text-sm font-semibold text-[#1E293B] mb-2 block">Baby's age (months)</label>
          <input
            type="range" min="0" max="12" value={ageMonths}
            onChange={(e) => setAgeMonths(parseInt(e.target.value))}
            className="w-full accent-[#3B82F6]"
          />
          <p className="text-center text-sm font-medium text-[#3B82F6] mt-1">{ageMonths} months old</p>
        </div>
        <div>
          <label className="text-sm font-semibold text-[#1E293B] mb-2 block">Baby's weight</label>
          <div className="flex gap-2">
            <input
              type="number"
              value={weight}
              onChange={(e) => setWeight(e.target.value)}
              min="1" max="40" step="0.5"
              className="flex-1 px-3 py-2 border-2 border-blue-200 rounded-xl bg-white focus:border-[#3B82F6] focus:outline-none"
            />
            <select
              value={unit}
              onChange={(e) => setUnit(e.target.value)}
              className="px-3 py-2 border-2 border-blue-200 rounded-xl bg-white focus:border-[#3B82F6] focus:outline-none"
            >
              <option value="lbs">lbs</option>
              <option value="kg">kg</option>
            </select>
          </div>
        </div>
      </div>

      {/* Results */}
      {weightNum > 0 && (
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-6">
          <div className="bg-blue-50 rounded-xl p-4 text-center">
            <p className="text-xs text-[#9CA3AF] font-semibold uppercase mb-1">Daily Intake</p>
            <p className="font-mono text-xl text-[#1D4ED8] font-bold">{cappedDailyOz} oz</p>
            <p className="text-xs text-[#9CA3AF]">{Math.round(cappedDailyOz * 29.57)} ml</p>
          </div>
          <div className="bg-blue-50 rounded-xl p-4 text-center">
            <p className="text-xs text-[#9CA3AF] font-semibold uppercase mb-1">Per Bottle</p>
            <p className="font-mono text-xl text-[#3B82F6]">{ozPerBottle} oz</p>
            <p className="text-xs text-[#9CA3AF]">{mlPerBottle} ml</p>
          </div>
          <div className="bg-blue-50 rounded-xl p-4 text-center">
            <p className="text-xs text-[#9CA3AF] font-semibold uppercase mb-1">Feeds/Day</p>
            <p className="font-mono text-xl text-[#3B82F6]">{feedsPerDay}</p>
          </div>
          <div className="bg-blue-50 rounded-xl p-4 text-center">
            <p className="text-xs text-[#9CA3AF] font-semibold uppercase mb-1">Every</p>
            <p className="font-mono text-xl text-[#3B82F6]">{intervalHrs} hrs</p>
          </div>
        </div>
      )}

      {/* Notes */}
      {feedType === "breastmilk" && (
        <div className="p-3 bg-blue-50 rounded-xl mb-6 text-sm text-[#1E293B]">
          <p className="font-semibold text-[#1D4ED8] mb-1">Breast Milk Note:</p>
          <p>
            The 2.5 oz per pound guide is written for formula. Breastfed babies usually take smaller,
            more frequent feedings, so use these numbers only as a rough starting point for pumped
            bottles and follow your baby's hunger and fullness cues.
          </p>
        </div>
      )}

      {totalDailyOz > 32 && (
        <div className="p-3 bg-yellow-50 border-2 border-yellow-200 rounded-xl mb-6 text-sm text-[#1E293B]">
          <p className="font-semibold mb-1">Note:</p>
          <p>
            Babies should usually drink no more than an average of about 32 oz (960 ml) of formula in 24 hours. The calculated amount
            ({totalDailyOz} oz) has been capped. Consult your pediatrician for personalized guidance.
          </p>
        </div>
      )}

      {/* Reference table */}
      <button
        type="button"
        onClick={() => setShowTable(!showTable)}
        className="text-sm font-bold text-[#3B82F6] hover:text-[#1D4ED8] transition mb-3"
      >
        {showTable ? "Hide" : "Show"} feeding guide by age
      </button>
      {showTable && (
        <div className="overflow-x-auto mt-2">
          <table className="w-full text-sm">
            <thead>
              <tr className="text-left border-b-2 border-blue-100">
                <th className="py-2 px-2 text-[#1E293B]">Age</th>
                <th className="py-2 px-2 text-[#1E293B]">Per Feed</th>
                <th className="py-2 px-2 text-[#1E293B]">How Often</th>
              </tr>
            </thead>
            <tbody>
              {AGE_DATA.map((row, i) => (
                <tr key={i} className={`border-b border-blue-50 hover:bg-blue-50 ${ageMonths >= row.minAge && ageMonths < row.maxAge ? "bg-blue-50 font-semibold" : ""}`}>
                  <td className="py-2 px-2 text-[#3B82F6]">{row.label}</td>
                  <td className="py-2 px-2 text-[#1E293B]">{row.perFeed}</td>
                  <td className="py-2 px-2 text-[#1E293B]">{row.how}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <p className="mt-6 text-xs text-[#9CA3AF] italic text-center">
        Based on the American Academy of Pediatrics guide of about 2.5 oz of formula per pound per day,
        up to about 32 oz. Feeds per day is an estimate used to split the daily amount into bottles.
        Always follow your pediatrician's personalized recommendations for your baby.
      </p>
    </div>
  );
}
