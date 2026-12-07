from bot import Bot


def test_answers_from_faq():
    bot = Bot()
    assert "14 days" in bot.reply("Can I return my order?")
    assert "Payme" in bot.reply("which payment methods?")
    assert "delivery" in bot.reply("how long is delivery").lower()


def test_unknown_question_goes_to_human():
    assert "team" in Bot().reply("Tell me a joke about penguins")


def test_keeps_history():
    bot = Bot()
    bot.reply("opening hours?")
    assert len(bot.history) == 2
