import {test, expect}  from '@playwright/test';
test ('on topic question get a real asnwer in the chat UI', async ({page})=> {
    //  Open the chatbot UI
    await page.goto ('http://127.0.0.1:8000/widget');

    //Ope the chat bubble by clicking on the chat icon
    await page.locator('#chatBubble').click();

    // Type a cybersecutiry  question in the input box (found by its id)
    await page.locator('#userInput').fill ('what is phising?');

    // Clikc on send button 
    await  page.locator ('#sendBtn').click();

    //  wait for the bot's reply to appear
    const botReply = page.locator('.message.bot').last();
    await expect(botReply).toBeVisible();

     // Verify the bot reply message
     await expect(botReply).not.toContainText('I can only help with topics related to cybersecurity');
});