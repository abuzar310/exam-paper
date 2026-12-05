// Students who filled in the "Who's studying today?" card before the dashboard counted them in Redis (from the owner's
// Discord alerts, 5 Dec 2026): the card went live on 3 Dec, Redis counting on 4 Dec 20:48 IST, and the 4 Dec 23:19 to
// 5 Dec 07:50 deploy had no counting at all. api/admin.mjs adds each one unless Redis already has that visitor;
// when Redis has it, the earlier join time from here is kept. Times are India time.
const t = (s) => new Date(`${s}:00+05:30`).getTime();
const BLR = "Bengaluru, Karnataka, India";
export const STUDENTS_BEFORE = [
  { id: "nxz0gn", name: "Mohammed Ilhan", course: "B.Com", college: "Don Bosco Degree College", place: BLR, device: "Phone · iPhone · iOS 18.7", visits: 5, first: t("2026-12-03T22:41"), last: t("2026-12-03T22:41") },
  { id: "3rau11", name: "ANEES", course: "B.Com", college: "Don Bosco Degree College", place: BLR, device: "Phone · V2403 · Android 16", visits: 5, first: t("2026-12-04T11:12"), last: t("2026-12-04T11:33") },
  { id: "7kg1tl", name: "Gadugina Yashavantha", course: "B.Com", college: "Bihe College", place: BLR, device: "Phone · 24094RAD4I · Android 16", visits: 1, first: t("2026-12-04T17:29"), last: t("2026-12-04T17:29") },
  { id: "9hbg34", name: "Nandish TG", course: "B.Com", college: "Bapuji Institute Of Hi-tech Education", place: BLR, device: "Phone · CPH2381 · Android 14", visits: 1, first: t("2026-12-04T17:46"), last: t("2026-12-04T17:46") },
  { id: "36930x", name: "Panduranga B", course: "B.Com", college: "M S B College Davanagere", place: BLR, device: "Phone · CPH2495 · Android 15", visits: 1, first: t("2026-12-04T17:58"), last: t("2026-12-04T17:58") },
  { id: "uzzq9l", name: "pradeep", course: "BBA", college: "RG college", place: BLR, device: "Computer · Windows 11", visits: 1, first: t("2026-12-05T03:28"), last: t("2026-12-05T03:28") },
];
