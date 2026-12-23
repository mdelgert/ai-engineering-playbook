// Optional real-browser click-through. Needs playwright-core and an installed Chrome.
// Usage: node e2e.mjs URL   (run against a THROWAWAY database: it creates and deletes data)
import assert from "node:assert/strict";
import { chromium } from "playwright-core";

const browser = await chromium.launch({ channel: "chrome", headless: true });
const page = await browser.newPage();
const step = (name) => console.log("PASS " + name);
try {
  await page.goto(process.argv[2]);
  await page.getByLabel("Title").fill("Browser made this");
  await page.getByRole("button", { name: "Save" }).click();
  await page.getByText("#1 [open] Browser made this").waitFor();
  step("create");
  await page.getByRole("link", { name: "edit" }).click();
  await page.getByLabel("Status").selectOption("closed");
  await page.getByRole("button", { name: "Save" }).click();
  await page.getByText("#1 [closed] Browser made this").waitFor();
  step("edit and close");
  await page.getByRole("link", { name: "delete" }).click();
  await page.getByRole("button", { name: "Delete" }).click();
  await page.getByText("No issues.").waitFor();
  step("delete with confirmation");
  await page.getByRole("button", { name: "Save" }).click();
  assert.equal(await page.getByRole("alert").innerText(), "Title is required.");
  step("validation message shown");
} finally {
  await browser.close();
}
