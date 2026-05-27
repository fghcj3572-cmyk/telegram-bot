from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InputMediaPhoto
)

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# =========================
# BOT TOKEN
# =========================

BOT_TOKEN = "8748890311:AAGPAa7ANyIsf8lbK2T5XZdk7doRqxmsKQ8"

# =========================
# ADMIN ID
# =========================

ADMIN_ID = 8224421096

# =========================
# IMAGES
# =========================

MAIN_PHOTO = "https://ne6-bd9be46d442c.herokuapp.com/stream/2346022?hash=6bfa23&d=true"

QR_CODE = "https://ne6-bd9be46d442c.herokuapp.com/stream/2347295?hash=7255da&d=true"

# =========================
# CHANNEL LINKS
# =========================

LINKS = {

    "cp":
    "https://t.me/+xxdZwiu1SDZjNjll",

    "mmsonly":
    "https://t.me/+Zun6rt3fDsM1Njc1",

    "viral":
    "https://t.me/+5oD7J1aGiPM1N2M1",

    "mix":
    """LINK 1 :-
https://t.me/+5oD7J1aGiPM1N2M1

LINK 2 :-
https://t.me/+xxdZwiu1SDZjNjll"""
}

# =========================
# PACKAGE NAMES
# =========================

PACKAGE_NAMES = {

    "cp": "CP",

    "mmsonly": "MMS ONLY",

    "viral": "MMS + INSTA VIRAL",

    "mix": "MIX ( CP + MMS )"
}

# =========================
# USER DATA
# =========================

user_packages = {}

# =========================
# START TEXT
# =========================

START_TEXT = """
🔥 Welcome To PREMIUM M M S 🔥

MMS = MASTER MIND STUFF
CP = CHEAP PRICES

💎 Premium Content Available
📈 Viral Instagram Content
🎬 Attractive Videos

👇 Choose An Option Below
"""

# =========================
# START BUTTONS
# =========================

START_BUTTONS = InlineKeyboardMarkup(
    [
        [
            InlineKeyboardButton(
                "BUY PREMIUM VIDEOS",
                callback_data="buy"
            )
        ],

        [
            InlineKeyboardButton(
                "MMS DEMO",
                callback_data="mmsdemo"
            ),

            InlineKeyboardButton(
                "CP DEMO",
                callback_data="cpdemo"
            )
        ]
    ]
)

# =========================
# BUY MENU
# =========================

BUY_TEXT = "🔥 BUY FROM HERE ALL TYPE 🔥"

BUY_BUTTONS = InlineKeyboardMarkup(
    [
        [
            InlineKeyboardButton(
                "CP ₹99",
                callback_data="cp"
            )
        ],

        [
            InlineKeyboardButton(
                "MMS ONLY ₹89",
                callback_data="mmsonly"
            )
        ],

        [
            InlineKeyboardButton(
                "MMS + INSTA VIRAL ₹139",
                callback_data="viral"
            )
        ],

        [
            InlineKeyboardButton(
                "MIX ( CP + MMS ) ₹199",
                callback_data="mix"
            )
        ],

        [
            InlineKeyboardButton(
                "🔙 BACK",
                callback_data="back"
            )
        ]
    ]
)

# =========================
# START COMMAND
# =========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_photo(
        photo=MAIN_PHOTO,
        caption=START_TEXT,
        reply_markup=START_BUTTONS
    )

# =========================
# PAYMENT PAGE
# =========================

async def payment_page(query, key, category, price, videos):

    user_packages[query.from_user.id] = key

    buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "📤 SEND PAYMENT SCREENSHOT",
                    callback_data="send_ss"
                )
            ],

            [
                InlineKeyboardButton(
                    "🔙 BACK",
                    callback_data="buy"
                )
            ]
        ]
    )

    await query.message.edit_media(

        media=InputMediaPhoto(

            media=QR_CODE,

            caption=f"""
🔥 PAYMENT DETAILS 🔥

📦 CATEGORY : {category}

💰 PRICE : ₹{price} FOR {videos}

━━━━━━━━━━━━━━

💳 UPI ID :- xmarke@ptaxis

━━━━━━━━━━━━━━

✅ AFTER PAYMENT : SEND SCREENSHOT 💥
🎊 GET LINK IN 2 SECOND ✅
"""
        ),

        reply_markup=buttons
    )

# =========================
# BUTTON SYSTEM
# =========================

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    # BUY MENU

    if query.data == "buy":

        await query.message.edit_media(

            media=InputMediaPhoto(
                media=MAIN_PHOTO,
                caption=BUY_TEXT
            ),

            reply_markup=BUY_BUTTONS
        )

    # BACK HOME

    elif query.data == "back":

        await query.message.edit_media(

            media=InputMediaPhoto(
                media=MAIN_PHOTO,
                caption=START_TEXT
            ),

            reply_markup=START_BUTTONS
        )

    # CP

    elif query.data == "cp":

        await payment_page(
            query,
            "cp",
            "CP",
            "99",
            "4000 VIDEOS"
        )

    # MMS ONLY

    elif query.data == "mmsonly":

        await payment_page(
            query,
            "mmsonly",
            "MMS ONLY",
            "89",
            "3000 VIDEOS"
        )

    # VIRAL

    elif query.data == "viral":

        await payment_page(
            query,
            "viral",
            "MMS + INSTA VIRAL",
            "139",
            "6000 VIDEOS"
        )

    # MIX

    elif query.data == "mix":

        await payment_page(
            query,
            "mix",
            "MIX ( CP + MMS )",
            "199",
            "15K VIDEOS"
        )

    # SEND SCREENSHOT

    elif query.data == "send_ss":

        await query.message.reply_text(
            "📤 PLEASE SEND PAYMENT SCREENSHOT"
        )

    # MMS DEMO

    elif query.data == "mmsdemo":

        buy_button = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        "🔥 BUY PREMIUM VIDEOS 🔥",
                        callback_data="buy"
                    )
                ]
            ]
        )

        # PHOTOS

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2349450?hash=e67b8b&d=true"
        )

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2349455?hash=94f996&d=true"
        )

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2349469?hash=106e13&d=true"
        )

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2349461?hash=1c2d97&d=true"
        )

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2349466?hash=cd9d90&d=true"
        )

        # VIDEOS

        await context.bot.send_video(
            chat_id=query.message.chat_id,
            video="https://ne6-bd9be46d442c.herokuapp.com/stream/2350412?hash=962110&d=true"
        )

        await context.bot.send_video(
            chat_id=query.message.chat_id,
            video="https://ne6-bd9be46d442c.herokuapp.com/stream/2350416?hash=1ab48b&d=true"
        )

        await context.bot.send_video(
            chat_id=query.message.chat_id,
            video="https://ne6-bd9be46d442c.herokuapp.com/stream/2350430?hash=c1a9b6&d=true"
        )

        await context.bot.send_video(
            chat_id=query.message.chat_id,
            video="https://ne6-bd9be46d442c.herokuapp.com/stream/2350436?hash=3db7ae&d=true",
            reply_markup=buy_button
        )

    # CP DEMO

    elif query.data == "cpdemo":

        buy_button = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        "🔥 BUY PREMIUM VIDEOS 🔥",
                        callback_data="buy"
                    )
                ]
            ]
        )

        # PHOTOS

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2350558?hash=0fa367&d=true"
        )

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2350560?hash=5a23ef&d=true"
        )

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2350562?hash=b8c712&d=true"
        )

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2350564?hash=e88a45&d=true"
        )

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo="https://ne6-bd9be46d442c.herokuapp.com/stream/2350565?hash=e10396&d=true"
        )

        # VIDEOS

        await context.bot.send_video(
            chat_id=query.message.chat_id,
            video="https://ne6-bd9be46d442c.herokuapp.com/stream/2350592?hash=a86896&d=true"
        )

        await context.bot.send_video(
            chat_id=query.message.chat_id,
            video="https://ne6-bd9be46d442c.herokuapp.com/stream/2350594?hash=819bd4&d=true"
        )

        await context.bot.send_video(
            chat_id=query.message.chat_id,
            video="https://ne6-bd9be46d442c.herokuapp.com/stream/2350595?hash=c79e9e&d=true",
            reply_markup=buy_button
        )

    # CONFIRM

    elif query.data.startswith("confirm_"):

        user_id = int(query.data.split("_")[1])

        package_key = user_packages.get(user_id)

        if not package_key:

            await query.answer(
                "PACKAGE NOT FOUND ❌",
                show_alert=True
            )
            return

        link = LINKS.get(package_key)

        await context.bot.send_message(

            chat_id=user_id,

            text=f"""
✅ PAYMENT CONFIRMED

🎊 HERE IS YOUR PREMIUM LINK 👇

{link}
"""
        )

        await query.answer(
            "LINK SENT SUCCESSFULLY ✅",
            show_alert=True
        )

    # REJECT

    elif query.data.startswith("reject_"):

        user_id = int(query.data.split("_")[1])

        await context.bot.send_message(

            chat_id=user_id,

            text="""
❌ PAYMENT NOT VERIFIED

PLEASE CONTACT ADMIN
"""
        )

        await query.answer(
            "PAYMENT REJECTED ❌",
            show_alert=True
        )

# =========================
# SCREENSHOT HANDLER
# =========================

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = update.message.from_user

    package_key = user_packages.get(user.id)

    if not package_key:

        package_name = "NOT SELECTED"

    else:

        package_name = PACKAGE_NAMES.get(package_key)

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "✅ CONFIRM",
                    callback_data=f"confirm_{user.id}"
                ),

                InlineKeyboardButton(
                    "❌ REJECT",
                    callback_data=f"reject_{user.id}"
                )
            ]
        ]
    )

    caption = f"""
🔥 NEW PAYMENT REQUEST 🔥

👤 NAME : {user.first_name}

🆔 USER ID : {user.id}

📦 PACKAGE : {package_name}
"""

    if update.message.photo:

        photo = update.message.photo[-1].file_id

    else:

        photo = update.message.document.file_id

    await context.bot.send_photo(

        chat_id=ADMIN_ID,

        photo=photo,

        caption=caption,

        reply_markup=keyboard
    )

    await update.message.reply_text(
        "✅ SCREENSHOT SENT TO ADMIN"
    )

# =========================
# MAIN APP
# =========================

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(
    CommandHandler("start", start)
)

app.add_handler(
    CallbackQueryHandler(button_click)
)

app.add_handler(
    MessageHandler(
        filters.PHOTO | filters.Document.IMAGE,
        handle_photo
    )
)

print("BOT RUNNING...")

app.run_polling()