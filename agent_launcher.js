// // agent/agent_launcher.js
// const puppeteer = require("puppeteer");

// (async () => {
//   const browser = await puppeteer.launch({
//     headless: false, // keep a window, needed for Zoom Web SDK rendering
//     executablePath: "/usr/bin/chromium-browser",
//     args: [
//       "--no-sandbox",
//       "--disable-setuid-sandbox",
//       "--use-fake-ui-for-media-stream",
//       "--use-fake-device-for-media-stream",
//       "--allow-file-access-from-files",
//     ],
//   });

//   const page = await browser.newPage();
//   await page.goto(`file:///app/agent/zoom_join.html`, {
//     waitUntil: "load",
//   });

//   console.log("Zoom agent page loaded.");
// })();
// // 

// agent/agent_launcher.js

//---------new code----------------

const puppeteer = require("puppeteer");

(async () => {
  const browser = await puppeteer.launch({
    headless: false, // keep a window, needed for Zoom Web SDK rendering
    executablePath: "/usr/bin/chromium-browser",
    args: [
      "--no-sandbox",
      "--disable-setuid-sandbox",
      "--use-fake-ui-for-media-stream",
      "--use-fake-device-for-media-stream",
      "--allow-file-access-from-files",
    ],
  });

  const page = await browser.newPage();
  await page.goto(`file:///app/agent/zoom_join.html`, {
    waitUntil: "load",
  });

  console.log("Zoom agent page loaded.");
})();