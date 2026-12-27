from odoo.tests import HttpCase, tagged

from .common import ToolBorrowTestMixin


@tagged('post_install', '-at_install', 'tool_borrow')
class TestTranslations(ToolBorrowTestMixin, HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_tool_borrow_fixtures()
        for lang in ('en_US', 'zh_TW'):
            cls.env['res.lang']._activate_lang(lang)
        cls.env['ir.module.module']._load_module_terms(['tool_borrow'], ['zh_TW'])

    def test_backend_labels(self):
        menu = self.env.ref('tool_borrow.menu_tool_borrow_root')
        for lang, name, label in [('en_US', 'Tool Borrow', 'Borrower'), ('zh_TW', '工具借用', '借用人')]:
            self.assertEqual(menu.with_context(lang=lang).name, name)
            fields = self.env['tool.loan'].with_context(lang=lang).fields_get(['user_id'])
            self.assertEqual(fields['user_id']['string'], label)

    def test_portal_follows_user_language(self):
        for lang, shown, hidden in [('en_US', 'Equipment Tools', '設備工具'), ('zh_TW', '設備工具', 'Equipment Tools')]:
            self.portal_user.lang = lang
            self.authenticate('tb_portal', 'tb_portal')
            page = self.url_open('/my/tools')
            self.assertEqual(page.status_code, 200)
            self.assertIn(shown, page.text)
            self.assertNotIn(hidden, page.text)
