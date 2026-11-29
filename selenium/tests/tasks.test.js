const { Builder, By, until } = require('selenium-webdriver');
const chrome = require('selenium-webdriver/chrome');
const fs = require('fs');
const path = require('path');

const base = process.env.BASE_URL || 'http://127.0.0.1:5000';
const evidence = path.resolve(__dirname, '../../screenshots');
fs.mkdirSync(evidence, { recursive: true });

async function waitForTaskList(driver) {
  await driver.wait(async (browser) => {
    const pathname = new URL(await browser.getCurrentUrl()).pathname;
    return pathname === '/' || pathname === '/tasks';
  }, 5000, 'Expected to reach the task list');
}

async function main() {
  const options = new chrome.Options();
  if (process.env.HEADLESS === '1') options.addArguments('--headless=new');
  const driver = await new Builder().forBrowser('chrome').setChromeOptions(options).build();
  const log = [];
  try {
    await driver.get(`${base}/add-task`);
    await driver.wait(until.elementLocated(By.name('title')), 5000);
    await driver.findElement(By.name('title')).sendKeys('Selenium assignment task');
    await driver.findElement(By.name('due_date')).sendKeys('12/31/2026');
    await driver.findElement(By.css('button[type="submit"]')).click();
    await waitForTaskList(driver);
    await driver.wait(until.elementLocated(By.xpath("//*[contains(., 'Selenium assignment task')]")), 5000);
    log.push('PASS add task');
    fs.writeFileSync(path.join(evidence, 'selenium-add-task.png'), await driver.takeScreenshot(), 'base64');

    await driver.get(`${base}/add-task`);
    const title = await driver.findElement(By.name('title'));
    await title.clear();
    await driver.findElement(By.css('button[type="submit"]')).click();
    const validity = await title.getAttribute('validationMessage');
    if (!validity) throw new Error('Expected browser to reject empty required title');
    log.push('PASS reject empty title (HTML required validation)');
    fs.writeFileSync(path.join(evidence, 'selenium-empty-title.png'), await driver.takeScreenshot(), 'base64');

    await driver.get(base);
    await driver.wait(until.elementLocated(By.linkText('Edit')), 5000);
    await driver.findElement(By.linkText('Edit')).click();
    await driver.wait(until.elementLocated(By.name('status')), 5000);
    await driver.findElement(By.name('status')).sendKeys('completed');
    await driver.findElement(By.css('button[type="submit"]')).click();
    await waitForTaskList(driver);
    await driver.wait(until.elementLocated(By.xpath("//*[contains(., 'Completed')]")), 5000);
    log.push('PASS update task status');
    fs.writeFileSync(path.join(evidence, 'selenium-update-status.png'), await driver.takeScreenshot(), 'base64');
  } catch (error) {
    log.push(`FAIL ${error.stack || error}`);
    throw error;
  } finally {
    fs.writeFileSync(path.join(__dirname, '../execution.log'), `${log.join('\n')}\n`);
    await driver.quit();
  }
}
main().catch((error) => { console.error(error); process.exitCode = 1; });
