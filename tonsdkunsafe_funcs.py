"""مولّد تلقائياً — مكتبة tonsdkunsafe لـ APL.

مكتبة tonsdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tonsdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TONSDKUNSAFE_FUNCS = {
    "تونسدك_كريبتو_يكسيبتيونس_ينفاليد_منيمونيكس_خطأ": "tonsdk.crypto.exceptions.InvalidMnemonicsError",
    "تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير": "tonsdk.contract.token.ft.jetton_minter.JettonMinter",
    "تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير_إنشاء_بيانات_سيل": "tonsdk.contract.token.ft.jetton_minter.JettonMinter.create_data_cell",
    "تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير_إنشاء_تشانج_ادمين_بودي": "tonsdk.contract.token.ft.jetton_minter.JettonMinter.create_change_admin_body",
    "تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير_إنشاء_مينت_بودي": "tonsdk.contract.token.ft.jetton_minter.JettonMinter.create_mint_body",
    "تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير_إنشاء_يديت_كونتينت_بودي": "tonsdk.contract.token.ft.jetton_minter.JettonMinter.create_edit_content_body",
    "تونسدك_كونتراكت_توكين_فت_جيتون_واليت_جيتون_واليت": "tonsdk.contract.token.ft.jetton_wallet.JettonWallet",
    "تونسدك_كونتراكت_توكين_فت_جيتون_واليت_جيتون_واليت_إنشاء_بورن_بودي": "tonsdk.contract.token.ft.jetton_wallet.JettonWallet.create_burn_body",
    "تونسدك_كونتراكت_توكين_فت_جيتون_واليت_جيتون_واليت_إنشاء_ترانسفير_بودي": "tonsdk.contract.token.ft.jetton_wallet.JettonWallet.create_transfer_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_سال_NFT_سال": "tonsdk.contract.token.nft.nft_sale.NFTSale",
    "تونسدك_كونتراكت_توكين_نفت_نفت_سال_NFT_سال_إنشاء_بيانات_سيل": "tonsdk.contract.token.nft.nft_sale.NFTSale.create_data_cell",
    "تونسدك_كونتراكت_توكين_نفت_نفت_سال_NFT_سال_إنشاء_كانسيل_بودي": "tonsdk.contract.token.nft.nft_sale.NFTSale.create_cancel_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_عنصر_NFT_عنصر": "tonsdk.contract.token.nft.nft_item.NFTItem",
    "تونسدك_كونتراكت_توكين_نفت_نفت_عنصر_NFT_عنصر_إنشاء_بيانات_سيل": "tonsdk.contract.token.nft.nft_item.NFTItem.create_data_cell",
    "تونسدك_كونتراكت_توكين_نفت_نفت_عنصر_NFT_عنصر_إنشاء_ترانسفير_بودي": "tonsdk.contract.token.nft.nft_item.NFTItem.create_transfer_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_عنصر_NFT_عنصر_إنشاء_جلب_ستاتيك_بيانات_بودي": "tonsdk.contract.token.nft.nft_item.NFTItem.create_get_static_data_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون": "tonsdk.contract.token.nft.nft_collection.NFTCollection",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_باتش_مينت_بودي": "tonsdk.contract.token.nft.nft_collection.NFTCollection.create_batch_mint_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_بيانات_سيل": "tonsdk.contract.token.nft.nft_collection.NFTCollection.create_data_cell",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_تشانج_ونير_بودي": "tonsdk.contract.token.nft.nft_collection.NFTCollection.create_change_owner_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_جلب_رويالتي_بارامس_بودي": "tonsdk.contract.token.nft.nft_collection.NFTCollection.create_get_royalty_params_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_رويالتي_سيل": "tonsdk.contract.token.nft.nft_collection.NFTCollection.create_royalty_cell",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_كونتينت_سيل": "tonsdk.contract.token.nft.nft_collection.NFTCollection.create_content_cell",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_مينت_بودي": "tonsdk.contract.token.nft.nft_collection.NFTCollection.create_mint_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_يديت_كونتينت_بودي": "tonsdk.contract.token.nft.nft_collection.NFTCollection.create_edit_content_body",
    "تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_إنشاء_وفتشين_وري_سيل": "tonsdk.contract.token.nft.nft_utils.create_offchain_uri_cell",
    "تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_بارس_وري": "tonsdk.contract.token.nft.nft_utils.parse_uri",
    "تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_بارس_وفتشين_وري_سيل": "tonsdk.contract.token.nft.nft_utils.parse_offchain_uri_cell",
    "تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_سيرياليز_وري": "tonsdk.contract.token.nft.nft_utils.serialize_uri",
    "تونسدك_كونتراكت_كونتراكت": "tonsdk.contract.Contract",
    "تونسدك_كونتراكت_كونتراكت_إنشاء_بيانات_سيل": "tonsdk.contract.Contract.create_data_cell",
    "تونسدك_كونتراكت_كونتراكت_إنشاء_حالة_ينيت": "tonsdk.contract.Contract.create_state_init",
    "تونسدك_كونتراكت_كونتراكت_إنشاء_كود_سيل": "tonsdk.contract.Contract.create_code_cell",
    "تونسدك_كونتراكت_كونتراكت_إنشاء_كومون_مسج_معلومات": "tonsdk.contract.Contract.create_common_msg_info",
    "تونسدك_كونتراكت_كونتراكت_إنشاء_يكستيرنال_ميساج_هيدير": "tonsdk.contract.Contract.create_external_message_header",
    "تونسدك_كونتراكت_كونتراكت_إنشاء_ينتيرنال_ميساج_هيدير": "tonsdk.contract.Contract.create_internal_message_header",
    "تونسدك_كونتراكت_كونتراكت_إنشاء_ينيت_يكستيرنال_ميساج": "tonsdk.contract.Contract.create_init_external_message",
    "تونسدك_كونتراكت_واليت_واليت_فيرسيون_ينوم": "tonsdk.contract.wallet.WalletVersionEnum",
    "تونسدك_كونتراكت_واليت_واليتس": "tonsdk.contract.wallet.Wallets",
    "تونسدك_كونتراكت_واليت_واليتس_إلى_ادر_بك": "tonsdk.contract.wallet.Wallets.to_addr_pk",
    "تونسدك_كونتراكت_واليت_واليتس_إنشاء": "tonsdk.contract.wallet.Wallets.create",
    "تونسدك_كونتراكت_واليت_واليتس_فروم_منيمونيكس": "tonsdk.contract.wallet.Wallets.from_mnemonics",
}

TONSDKUNSAFE_CONSTS = {
    "تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_CHUNK_DATA_بريفيكس": "tonsdk.contract.token.nft.nft_utils.CHUNK_DATA_PREFIX",
    "تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_SNAKE_DATA_بريفيكس": "tonsdk.contract.token.nft.nft_utils.SNAKE_DATA_PREFIX",
    "تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_وفتشين_كونتينت_بريفيكس": "tonsdk.contract.token.nft.nft_utils.OFFCHAIN_CONTENT_PREFIX",
    "تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_ونتشين_كونتينت_بريفيكس": "tonsdk.contract.token.nft.nft_utils.ONCHAIN_CONTENT_PREFIX",
}

IMPORT_MODULES = ['tonsdk', 'tonsdk.boc.dict.find_common_prefix', 'tonsdk.boc.dict.serialize_dict', 'tonsdk.contract', 'tonsdk.contract.token.ft.jetton_minter', 'tonsdk.contract.token.ft.jetton_wallet', 'tonsdk.contract.token.nft.nft_collection', 'tonsdk.contract.token.nft.nft_item', 'tonsdk.contract.token.nft.nft_sale', 'tonsdk.contract.token.nft.nft_utils', 'tonsdk.contract.wallet', 'tonsdk.crypto.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:tonsdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TONSDKUNSAFE_HELP = [
    "# tonsdkunsafe - مكتبة tonsdk للغة APL",
]

_TONSDKUNSAFE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tonsdkunsafe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TONSDKUNSAFE_CONSTS:
        return TONSDKUNSAFE_CONSTS[word]
    if word in TONSDKUNSAFE_FUNCS:
        return TONSDKUNSAFE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TONSDKUNSAFE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TONSDKUNSAFE_TOKEN.sub(_tonsdkunsafe_replace, text)
