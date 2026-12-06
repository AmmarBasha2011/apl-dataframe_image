"""مولّد تلقائياً — مكتبة dataframe_image لـ APL.

مكتبة dataframe_image للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dataframe_image، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAFRAME_IMAGE_FUNCS = {
    "داتافرام_يماج_بد_هتمل_ستيلير_2_هتمل": "dataframe_image.pd_html.styler2html",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_بروسير_بلاتفورم": "dataframe_image.download-chrome-headless-shell.BrowserPlatform",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_بروسير_بلاتفورم_جلب_فولدير": "dataframe_image.download-chrome-headless-shell.BrowserPlatform.get_folder",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_بروسير_بلاتفورم_يدينتيفي_كورينت_وس": "dataframe_image.download-chrome-headless-shell.BrowserPlatform.identify_current_os",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_تشروم_ريليس_تشانيل": "dataframe_image.download-chrome-headless-shell.ChromeReleaseChannel",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_جد_يكسيكوتابل_مسار": "dataframe_image.download-chrome-headless-shell.find_executable_path",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_جلب_آخر_كنون_جود_ريليس_فور_تشانيل": "dataframe_image.download-chrome-headless-shell.get_last_known_good_release_for_channel",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_دونلود_ملف": "dataframe_image.download-chrome-headless-shell.download_file",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_ريسولف_بويلد_يد": "dataframe_image.download-chrome-headless-shell.resolve_build_id",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_ريسولف_دونلود_مسار": "dataframe_image.download-chrome-headless-shell.resolve_download_path",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_ريسولف_دونلود_ورل": "dataframe_image.download-chrome-headless-shell.resolve_download_url",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_ريلاتيف_يكسيكوتابل_مسار": "dataframe_image.download-chrome-headless-shell.relative_executable_path",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_مين": "dataframe_image.download-chrome-headless-shell.main",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_يكستراكت_اضمم": "dataframe_image.download-chrome-headless-shell.extract_zip",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_ينسور_ديريكتوري_يكسيستس": "dataframe_image.download-chrome-headless-shell.ensure_directory_exists",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير": "dataframe_image.converter.browser.base.BrowserConverter",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_بويلد_فاليد_هتمل": "dataframe_image.converter.browser.base.BrowserConverter.build_valid_html",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_جلب_كس": "dataframe_image.converter.browser.base.BrowserConverter.get_css",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_ريبر_بنج_غلاف": "dataframe_image.converter.browser.base.BrowserConverter.repr_png_wrapper",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_سكرينشوت": "dataframe_image.converter.browser.base.BrowserConverter.screenshot",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_شاولد_ينلارج": "dataframe_image.converter.browser.base.BrowserConverter.should_enlarge",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_شغّل": "dataframe_image.converter.browser.base.BrowserConverter.run",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_فيناليز_يماج": "dataframe_image.converter.browser.base.BrowserConverter.finalize_image",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_كروب": "dataframe_image.converter.browser.base.BrowserConverter.crop",
    "داتافرام_يماج_كونفيرتير_بروسير_بليوريغت_كونفيرتير_اسينك_بلي_وريغت_كونفيرتير": "dataframe_image.converter.browser.playwright_converter.AsyncPlayWrightConverter",
    "داتافرام_يماج_كونفيرتير_بروسير_بليوريغت_كونفيرتير_اسينك_بلي_وريغت_كونفيرتير_سكرينشوت": "dataframe_image.converter.browser.playwright_converter.AsyncPlayWrightConverter.screenshot",
    "داتافرام_يماج_كونفيرتير_بروسير_بليوريغت_كونفيرتير_اسينك_بلي_وريغت_كونفيرتير_شغّل": "dataframe_image.converter.browser.playwright_converter.AsyncPlayWrightConverter.run",
    "داتافرام_يماج_كونفيرتير_بروسير_بليوريغت_كونفيرتير_بلي_وريغت_كونفيرتير": "dataframe_image.converter.browser.playwright_converter.PlayWrightConverter",
    "داتافرام_يماج_كونفيرتير_بروسير_بليوريغت_كونفيرتير_بلي_وريغت_كونفيرتير_سكرينشوت": "dataframe_image.converter.browser.playwright_converter.PlayWrightConverter.screenshot",
    "داتافرام_يماج_كونفيرتير_بروسير_تشروم_كونفيرتير_تشروم_كونفيرتير": "dataframe_image.converter.browser.chrome_converter.ChromeConverter",
    "داتافرام_يماج_كونفيرتير_بروسير_تشروم_كونفيرتير_تشروم_كونفيرتير_سكرينشوت": "dataframe_image.converter.browser.chrome_converter.ChromeConverter.screenshot",
    "داتافرام_يماج_كونفيرتير_بروسير_تشروم_كونفيرتير_جلب_تشروم_مسار": "dataframe_image.converter.browser.chrome_converter.get_chrome_path",
    "داتافرام_يماج_كونفيرتير_بروسير_تشروم_كونفيرتير_جلب_سيستيم": "dataframe_image.converter.browser.chrome_converter.get_system",
    "داتافرام_يماج_كونفيرتير_بروسير_تشروم_كونفيرتير_ماك_ريبر_بنج": "dataframe_image.converter.browser.chrome_converter.make_repr_png",
    "داتافرام_يماج_كونفيرتير_بروسير_سيلينيوم_كونفيرتير_سيلينيوم_كونفيرتير": "dataframe_image.converter.browser.selenium_converter.SeleniumConverter",
    "داتافرام_يماج_كونفيرتير_بروسير_سيلينيوم_كونفيرتير_سيلينيوم_كونفيرتير_سكرينشوت": "dataframe_image.converter.browser.selenium_converter.SeleniumConverter.screenshot",
    "داتافرام_يماج_كونفيرتير_بروسير_هتمل_2_يماج_كونفيرتير_هتمل_2_يماج_كونفيرتير": "dataframe_image.converter.browser.html2image_converter.Html2ImageConverter",
    "داتافرام_يماج_كونفيرتير_بروسير_هتمل_2_يماج_كونفيرتير_هتمل_2_يماج_كونفيرتير_سكرينشوت": "dataframe_image.converter.browser.html2image_converter.Html2ImageConverter.screenshot",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_بارس_هتمل": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.parse_html",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_بارس_ينتو_روس": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.parse_into_rows",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_برينت_تابل": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.print_table",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_جلب_رو_هيغتس": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.get_row_heights",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_جلب_كل_نص_ويدثس": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.get_all_text_widths",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_جلب_نص_اليجن": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.get_text_align",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_جلب_نص_ويدث": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.get_text_width",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_شغّل": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.run",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_كالكولات_كول_ويدثس": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.calculate_col_widths",
    "داتافرام_يماج_كونفيرتير_ماتبلوتليب_تابل_ماتبلوتليب_تابل_كونفيرتير_وراب_كول": "dataframe_image.converter.matplotlib_table.MatplotlibTableConverter.wrap_col",
}

DATAFRAME_IMAGE_CONSTS = {
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_تشروم_FOR_تيستينج_بوبليك_BASE_URL": "dataframe_image.download-chrome-headless-shell.CHROME_FOR_TESTING_PUBLIC_BASE_URL",
    "داتافرام_يماج_دونلود_تشروم_هيدليس_شيل_تشروم_LAST_KNOWN_GOOD_فيرسيون": "dataframe_image.download-chrome-headless-shell.CHROME_LAST_KNOWN_GOOD_VERSION",
    "داتافرام_يماج_كونفيرتير_بروسير_أساس_بروسير_كونفيرتير_MAX_IMAGE_SIZE": "dataframe_image.converter.browser.base.BrowserConverter.MAX_IMAGE_SIZE",
}

IMPORT_MODULES = ['dataframe_image', 'dataframe_image.converter.browser.base', 'dataframe_image.converter.browser.chrome_converter', 'dataframe_image.converter.browser.html2image_converter', 'dataframe_image.converter.browser.playwright_converter', 'dataframe_image.converter.browser.selenium_converter', 'dataframe_image.converter.matplotlib_table', 'dataframe_image.download-chrome-headless-shell', 'dataframe_image.pd_html']
IMPORT_CHECK = r"(?<![\w.])(?:dataframe_image)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAFRAME_IMAGE_HELP = [
    "# dataframe_image - مكتبة dataframe_image للغة APL",
]

_DATAFRAME_IMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dataframe_image_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAFRAME_IMAGE_CONSTS:
        return DATAFRAME_IMAGE_CONSTS[word]
    if word in DATAFRAME_IMAGE_FUNCS:
        return DATAFRAME_IMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAFRAME_IMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAFRAME_IMAGE_TOKEN.sub(_dataframe_image_replace, text)
