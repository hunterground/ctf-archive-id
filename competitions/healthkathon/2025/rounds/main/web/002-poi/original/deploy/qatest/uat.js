const puppeteer = require("puppeteer");

const BASE_URL = process.env.BASE_URL || "http://localhost:8081";
const USERNAME = process.env.USERNAME || "redacted";
const PASSWORD = process.env.PASSWORD || "redacted";

let browser;
let page;

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function initBrowser() {
  if (!browser) {
    console.log("[*] Launching browser (once)...");
    browser = await puppeteer.launch({
      headless: true,
      args: [
        "--no-sandbox",
        "--disable-setuid-sandbox",
        "--disable-dev-shm-usage",
        "--disable-gpu",
        "--no-gpu",
        "--disable-default-apps",
        "--disable-translate",
        "--disable-device-discovery-notifications",
        "--disable-software-rasterizer",
        "--disable-xss-auditor",
      ],
    });
  }

  if (!page) {
    page = await browser.newPage();
  }
}

async function isLoggedIn() {
  try {
    await page.goto(`${BASE_URL}/dashboard`, { waitUntil: "networkidle2" });
    const currentUrl = page.url();
    const loggedIn = currentUrl.includes("/dashboard");

    if (loggedIn) {
      console.log("[+] Session still valid (on dashboard).");
    } else {
      console.log("[-] Not logged in (redirected to:", currentUrl, ")");
    }

    return loggedIn;
  } catch (err) {
    console.error("[!] Error while checking login state:", err.message);
    return false;
  }
}

async function doLoginOnce() {
  console.log("[*] Opening login page...");
  await page.goto(`${BASE_URL}/login`, { waitUntil: "networkidle2" });

  await page.evaluate(() => {
    const u = document.querySelector("input[name=username]");
    const p = document.querySelector("input[name=password]");
    if (u) u.value = "";
    if (p) p.value = "";
  });

  await page.type("input[name=username]", USERNAME, { delay: 20 });
  await page.type("input[name=password]", PASSWORD, { delay: 20 });

  await Promise.all([
    page.click("button[type=submit]"),
    page.waitForNavigation({ waitUntil: "networkidle2" }),
  ]);

  const currentUrl = page.url();
  if (currentUrl.includes("/dashboard")) {
    console.log("[+] Login success! Now at dashboard.");
    return true;
  } else {
    console.log("[-] Login failed, still at:", currentUrl);
    return false;
  }
}

async function loginWithRetry(maxRetries = 3, delayMs = 3000) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      console.log(`[*] Login attempt ${attempt}/${maxRetries}...`);
      const success = await doLoginOnce();
      if (success) {
        return true;
      }
    } catch (err) {
      console.error(`[!] Error on login attempt ${attempt}:`, err.message);
    }

    if (attempt < maxRetries) {
      console.log(`[*] Waiting ${delayMs}ms before next login attempt...`);
      await sleep(delayMs);
    }
  }

  console.error("[-] All login attempts failed.");
  return false;
}

async function mainLoop() {
  await initBrowser();

  while (true) {
    try {
      const loggedIn = await isLoggedIn();
      if (!loggedIn) {
        console.log("[*] Session is not valid. Trying to login...");
        const success = await loginWithRetry(5, 5000);
        if (!success) {
          console.log("[*] Login still failed, waiting 10 seconds before retry cycle...");
          await sleep(10000);
          continue;
        }
      }

      const content = await page.content();
      console.log("[*] Dashboard HTML length:", content.length);

      await sleep(5000);
    } catch (err) {
      console.error("[!] Error in main loop:", err.message);
      await sleep(5000);
    }
  }
}

mainLoop().catch(async (err) => {
  console.error("[!] Fatal error in mainLoop:", err);
  if (browser) {
    await browser.close();
  }
  process.exit(1);
});
