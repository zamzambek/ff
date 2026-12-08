// Заключительный слайд «Стратегический партнёр презентации»
module.exports = function ({ pres, C, para }) {
  const s = pres.addSlide({ masterName: "Титульный" });
  const x = 0.8, w = 5.8;
  s.addText("СТРАТЕГИЧЕСКИЙ ПАРТНЁР ПРЕЗЕНТАЦИИ", {
    x, y: 1.05, w, h: 0.35, fontSize: 13, bold: true, charSpacing: 3, color: C.text2,
    margin: 0, isTextBox: true, objectName: "Статус партнёра",
  });
  s.addText("KAINAP", {
    x, y: 1.75, w, h: 1.55, fontSize: 100, bold: true, color: C.text2, charSpacing: 1,
    margin: 0, valign: "middle", isTextBox: true, objectName: "Название партнёра",
  });
  para(s, "Будущих врачей готовим уже сегодня.", x, 3.55, w, 0.5, { fontSize: 22, color: C.text1 });
  para(s, "Химия  •  Биология  •  ОРТ", x, 4.45, w, 0.4, { fontSize: 18, color: C.accent2, charSpacing: 1 });
  para(s, "@kainap.kg", x, 4.95, w, 0.4, { fontSize: 18, bold: true, color: C.text1 });
  para(s, "На правах абсолютно нескромной саморекламы.", x, 6.6, w, 0.3, { fontSize: 12, italic: true, color: C.accent2 });
  s.addNotes("Заключительный слайд. Правая половина оставлена свободной для мемного изображения.");
};
