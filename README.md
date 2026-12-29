Last updated: 2026-12-08

# مكتبة tonsdkunsafe للغة APL

مكتبة tonsdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tonsdk`.

## التثبيت

```
عمار مكتبة تحميل tonsdkunsafe
```

أو من داخل مشروعك:

```apl
استورد tonsdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tonsdk`، فلازم تكون متسطبة:

```
pip install tonsdkunsafe
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 42، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تونسدك_كريبتو_يكسيبتيونس_ينفاليد_منيمونيكس_خطأ` | `tonsdk.crypto.exceptions.InvalidMnemonicsError` | دالة |
| `تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير` | `tonsdk.contract.token.ft.jetton_minter.JettonMinter` | دالة |
| `تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير_إنشاء_بيانات_سيل` | `tonsdk.contract.token.ft.jetton_minter.JettonMinter.create_data_cell` | دالة |
| `تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير_إنشاء_تشانج_ادمين_بودي` | `tonsdk.contract.token.ft.jetton_minter.JettonMinter.create_change_admin_body` | دالة |
| `تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير_إنشاء_مينت_بودي` | `tonsdk.contract.token.ft.jetton_minter.JettonMinter.create_mint_body` | دالة |
| `تونسدك_كونتراكت_توكين_فت_جيتون_مينتير_جيتون_مينتير_إنشاء_يديت_كونتينت_بودي` | `tonsdk.contract.token.ft.jetton_minter.JettonMinter.create_edit_content_body` | دالة |
| `تونسدك_كونتراكت_توكين_فت_جيتون_واليت_جيتون_واليت` | `tonsdk.contract.token.ft.jetton_wallet.JettonWallet` | دالة |
| `تونسدك_كونتراكت_توكين_فت_جيتون_واليت_جيتون_واليت_إنشاء_بورن_بودي` | `tonsdk.contract.token.ft.jetton_wallet.JettonWallet.create_burn_body` | دالة |
| `تونسدك_كونتراكت_توكين_فت_جيتون_واليت_جيتون_واليت_إنشاء_ترانسفير_بودي` | `tonsdk.contract.token.ft.jetton_wallet.JettonWallet.create_transfer_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_سال_NFT_سال` | `tonsdk.contract.token.nft.nft_sale.NFTSale` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_سال_NFT_سال_إنشاء_بيانات_سيل` | `tonsdk.contract.token.nft.nft_sale.NFTSale.create_data_cell` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_سال_NFT_سال_إنشاء_كانسيل_بودي` | `tonsdk.contract.token.nft.nft_sale.NFTSale.create_cancel_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_عنصر_NFT_عنصر` | `tonsdk.contract.token.nft.nft_item.NFTItem` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_عنصر_NFT_عنصر_إنشاء_بيانات_سيل` | `tonsdk.contract.token.nft.nft_item.NFTItem.create_data_cell` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_عنصر_NFT_عنصر_إنشاء_ترانسفير_بودي` | `tonsdk.contract.token.nft.nft_item.NFTItem.create_transfer_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_عنصر_NFT_عنصر_إنشاء_جلب_ستاتيك_بيانات_بودي` | `tonsdk.contract.token.nft.nft_item.NFTItem.create_get_static_data_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون` | `tonsdk.contract.token.nft.nft_collection.NFTCollection` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_باتش_مينت_بودي` | `tonsdk.contract.token.nft.nft_collection.NFTCollection.create_batch_mint_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_بيانات_سيل` | `tonsdk.contract.token.nft.nft_collection.NFTCollection.create_data_cell` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_تشانج_ونير_بودي` | `tonsdk.contract.token.nft.nft_collection.NFTCollection.create_change_owner_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_جلب_رويالتي_بارامس_بودي` | `tonsdk.contract.token.nft.nft_collection.NFTCollection.create_get_royalty_params_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_رويالتي_سيل` | `tonsdk.contract.token.nft.nft_collection.NFTCollection.create_royalty_cell` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_كونتينت_سيل` | `tonsdk.contract.token.nft.nft_collection.NFTCollection.create_content_cell` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_مينت_بودي` | `tonsdk.contract.token.nft.nft_collection.NFTCollection.create_mint_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_كوليكتيون_NFT_كوليكتيون_إنشاء_يديت_كونتينت_بودي` | `tonsdk.contract.token.nft.nft_collection.NFTCollection.create_edit_content_body` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_إنشاء_وفتشين_وري_سيل` | `tonsdk.contract.token.nft.nft_utils.create_offchain_uri_cell` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_بارس_وري` | `tonsdk.contract.token.nft.nft_utils.parse_uri` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_بارس_وفتشين_وري_سيل` | `tonsdk.contract.token.nft.nft_utils.parse_offchain_uri_cell` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_سيرياليز_وري` | `tonsdk.contract.token.nft.nft_utils.serialize_uri` | دالة |
| `تونسدك_كونتراكت_كونتراكت` | `tonsdk.contract.Contract` | دالة |
| `تونسدك_كونتراكت_كونتراكت_إنشاء_بيانات_سيل` | `tonsdk.contract.Contract.create_data_cell` | دالة |
| `تونسدك_كونتراكت_كونتراكت_إنشاء_حالة_ينيت` | `tonsdk.contract.Contract.create_state_init` | دالة |
| `تونسدك_كونتراكت_كونتراكت_إنشاء_كود_سيل` | `tonsdk.contract.Contract.create_code_cell` | دالة |
| `تونسدك_كونتراكت_كونتراكت_إنشاء_كومون_مسج_معلومات` | `tonsdk.contract.Contract.create_common_msg_info` | دالة |
| `تونسدك_كونتراكت_كونتراكت_إنشاء_يكستيرنال_ميساج_هيدير` | `tonsdk.contract.Contract.create_external_message_header` | دالة |
| `تونسدك_كونتراكت_كونتراكت_إنشاء_ينتيرنال_ميساج_هيدير` | `tonsdk.contract.Contract.create_internal_message_header` | دالة |
| `تونسدك_كونتراكت_كونتراكت_إنشاء_ينيت_يكستيرنال_ميساج` | `tonsdk.contract.Contract.create_init_external_message` | دالة |
| `تونسدك_كونتراكت_واليت_واليت_فيرسيون_ينوم` | `tonsdk.contract.wallet.WalletVersionEnum` | دالة |
| `تونسدك_كونتراكت_واليت_واليتس` | `tonsdk.contract.wallet.Wallets` | دالة |
| `تونسدك_كونتراكت_واليت_واليتس_إلى_ادر_بك` | `tonsdk.contract.wallet.Wallets.to_addr_pk` | دالة |
| `تونسدك_كونتراكت_واليت_واليتس_إنشاء` | `tonsdk.contract.wallet.Wallets.create` | دالة |
| `تونسدك_كونتراكت_واليت_واليتس_فروم_منيمونيكس` | `tonsdk.contract.wallet.Wallets.from_mnemonics` | دالة |
| `تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_CHUNK_DATA_بريفيكس` | `tonsdk.contract.token.nft.nft_utils.CHUNK_DATA_PREFIX` | ثابت |
| `تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_SNAKE_DATA_بريفيكس` | `tonsdk.contract.token.nft.nft_utils.SNAKE_DATA_PREFIX` | ثابت |
| `تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_وفتشين_كونتينت_بريفيكس` | `tonsdk.contract.token.nft.nft_utils.OFFCHAIN_CONTENT_PREFIX` | ثابت |
| `تونسدك_كونتراكت_توكين_نفت_نفت_وتيلس_ونتشين_كونتينت_بريفيكس` | `tonsdk.contract.token.nft.nft_utils.ONCHAIN_CONTENT_PREFIX` | ثابت |
