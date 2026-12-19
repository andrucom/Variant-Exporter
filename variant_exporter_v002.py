### VARIANT EXPORTER FOR SUBSTANCE PAINTER ###

# VERSION 0.0.2
# Made by DeepSeek and ostap_bender/aachup
# Added: RU/EN localization, suffix-at-end naming

# Verified for SB 12.2.0


import os
import json
import traceback
import shutil
import itertools
import substance_painter.ui
import substance_painter.project
import substance_painter.textureset
import substance_painter.export
import substance_painter.layerstack
import substance_painter.resource
from PySide6 import QtWidgets, QtCore, QtGui

plugin_widgets = []


# ============================================================================
# ЛОКАЛИЗАЦИЯ
# ============================================================================
class L:
    """Минималистичная локализация: словарь строк + текущий язык."""
    current = "ru"

    strings = {
        "ru": {
            "window_title": "Variant Exporter — Продвинутый менеджер",
            "export_path": "<b>Путь для экспорта:</b>",
            "browse": "📁 Обзор...",
            "browse_folder_title": "Выберите папку для экспорта",
            "preset": "<b>Пресет:</b>",
            "size": "<b>Размер:</b>",
            "size_from_preset": "Из пресета",
            "language": "<b>Язык:</b>",
            "create_subfolders": "Создавать папки для каждого варианта",
            "create_subfolders_tip":
                "Вкл: ИмяВарианта/ИмяUV_ИмяВарианта_ИмяКарты.png\n"
                "Выкл: ИмяUV_ИмяВарианта_ИмяКарты.png (всё в базовой папке)",
            "refresh_folders": "🔄 Обновить список папок из проекта",
            "auto_creator": "🎲 Авто-создатель вариантов",
            "variants_label": "<b>Варианты экспорта:</b>",
            "add_variant": "➕ Создать (A)",
            "remove_variant": "➖ Удалить (R)",
            "move_up": "⬆ Вверх",
            "move_down": "⬇ Вниз",
            "select_variant_hint": "<b>Выберите вариант слева или создайте новый</b>",
            "tree_header": "Папки в проекте",
            "run_export": "🚀 ЭКСПОРТИРОВАТЬ ВСЕ ВАРИАНТЫ (S)",
            "right_label_active": "Включенные папки для:",
            "right_label_global_hint": "(🌍 = во всех вариантах)",
            "ctx_rename": "✏️ Переименовать",
            "ctx_duplicate": "📑 Дублировать (D)",
            "ctx_delete": "❌ Удалить (R)",
            "ctx_make_global": "🌍 Сделать общей (во всех вариантах)",
            "ctx_remove_global": "🌍 Убрать из общих",
            "dlg_new_variant_title": "Новый вариант",
            "dlg_new_variant_prompt": "Введите кастомное имя (например, blue_1):",
            "dlg_rename_title": "Переименовать вариант",
            "dlg_rename_prompt": "Введите новое имя:",
            "log_presets_loaded": "✅ Загружено пресетов: {n}",
            "log_presets_failed": "⚠ Не удалось загрузить пресеты: {e}",
            "log_config_loaded": "✅ Загружено {n} вариантов, глобальных папок: {g}.",
            "log_config_load_error": "⚠ Ошибка загрузки конфига: {e}",
            "log_config_save_error": "⚠ Ошибка сохранения конфига: {e}",
            "log_variant_exists": "⚠ Вариант '{name}' уже существует.",
            "log_variant_created": "➕ Создан вариант: {name}",
            "log_variant_deleted": "➖ Вариант '{name}' удален.",
            "log_variant_renamed": "✏️ Вариант '{old}' переименован в '{new}'",
            "log_variant_duplicated": "📑 Создана копия варианта: {name}",
            "log_global_removed": "🌍 '{path}' больше не общая.",
            "log_global_added": "🌍 '{path}' теперь общая для всех вариантов.",
            "log_global_click_hint": "ℹ️ '{path}' — глобальная. Снять через ПКМ → «Убрать из общих».",
            "log_refresh_start": "🔄 Обновление списка папок...",
            "log_project_not_open": "❌ Проект не открыт.",
            "log_project_not_open_short": "❌ Ошибка: проект не открыт.",
            "log_ts_list": "   Texture sets: {ts}",
            "log_active_ts": "   Активный TS: {ts}",
            "log_active_ts_err": "   ⚠ get_active_texture_set: {e}",
            "log_all_ts_err": "   ⚠ all_texture_sets: {e}",
            "log_root_nodes_err": "   ❌ get_root_nodes: {e}",
            "log_root_nodes_count": "   Корневых нод: {n}",
            "log_empty_folders": "   ⚠ Пусто. Проверь, что в проекте есть папки (Folder) на верхнем уровне.",
            "log_build_err": "   ⚠ build: {e}",
            "log_top_level_folders": "   Папок верхнего уровня: {n}",
            "log_export_start": "🚀 Старт. Пресет: {preset}",
            "log_global_count": "🌍 Общих папок: {n}",
            "log_variant_processing": "--- Вариант: {name} (папок: {n}, из них общих: {g}) ---",
            "log_ts_exported": "  ✅ {ts} -> {path}",
            "log_ts_error": "  ❌ Ошибка {ts}: {e}",
            "log_export_done": "🏁 Все варианты обработаны!",
            "log_no_preset": "❌ Не выбран пресет экспорта.",
            "log_no_folders_for_variation": "⚠ В проекте нет папок для вариации.",
            "log_auto_generated": "🎲 Авто-генератор: {new} новых, {over} перезаписано (осей: {axes}, общих папок: {glob}).",
            "log_no_stack": "⚠ Нет ни стека, ни Texture Set.",
            "log_active_stack_err": "⚠ get_active_stack: {e}",
            "log_get_stack_err": "⚠ tset.get_stack(): {e}",
            "log_root_layer_nodes_err": "⚠ get_root_layer_nodes({label}): {e}",
            "auto_window_title": "🎲 Авто-создатель вариантов",
            "auto_info": (
                "<b>Как пользоваться:</b><br>"
                "1. Двойным кликом по папке слева — добавьте её как «ось вариации».<br>"
                "2. <b>Первая</b> добавленная папка = <b>главная ось</b> (например, <i>color</i>).<br>"
                "3. Следующие оси — подключаются по очереди (<i>skin</i>, потом <i>other</i>, ...).<br>"
                "4. Порядок осей можно менять стрелками ⬆/⬇.<br>"
                "5. Нажмите «Сгенерировать».<br><br>"
                "<span style='color:#2b579a;'>🌍 Папки, помеченные как «общие» в главном окне, "
                "не участвуют в осях и автоматически включены во все варианты.</span>"
            ),
            "auto_folders_label": "<b>Папки проекта:</b>",
            "auto_tree_header": "Папки",
            "auto_add_axis": "➡ Добавить как ось (двойной клик)",
            "auto_axes_label": "<b>Оси вариации (сверху вниз):</b>",
            "auto_remove_axis": "➖ Удалить ось",
            "auto_cumulative": "Создавать промежуточные уровни  (black → black_skin1 → black_skin1_details1)",
            "auto_clear": "Очистить существующие варианты перед генерацией",
            "auto_generate": "🎲 СГЕНЕРИРОВАТЬ ВАРИАНТЫ",
            "auto_global_suffix": "  🌍 (общая)",
            "auto_axis_already_title": "Уже добавлено",
            "auto_axis_already_msg": "Папка '{path}' уже является осью.",
            "auto_axis_is_global_title": "Это общая папка",
            "auto_axis_is_global_msg": (
                "Папка «{path}» помечена как общая (🌍) и включена во все варианты.\n\n"
                "Снимите её из «общих» в главном окне (ПКМ по папке), "
                "если хотите использовать как ось."
            ),
            "auto_no_options_title": "Нет вариантов",
            "auto_no_options_msg": (
                "Папка «{path}» не содержит дочерних папок.\n\n"
                "Ось должна содержать папки-варианты (например, black / white / green), "
                "а не слои."
            ),
            "auto_no_axes_title": "Нет осей",
            "auto_no_axes_msg": "Добавьте хотя бы одну папку-ось (двойной клик).",
            "auto_axes_item": "{i}. {name}  ({n} вариантов){suffix}",
            "auto_axes_item_suffix_main": "  [главная]",
            "auto_preview_header": "Будет создано вариантов: {n}",
            "auto_preview_global": "🌍 Общих папок (включены всегда): {n}",
            "auto_preview_item": "  • {name}",
            "auto_preview_more": "  … и ещё {n}",
        },
        "en": {
            "window_title": "Variant Exporter — Advanced Manager",
            "export_path": "<b>Export path:</b>",
            "browse": "📁 Browse...",
            "browse_folder_title": "Choose export folder",
            "preset": "<b>Preset:</b>",
            "size": "<b>Size:</b>",
            "size_from_preset": "From preset",
            "language": "<b>Language:</b>",
            "create_subfolders": "Create folders for each variant",
            "create_subfolders_tip":
                "On: VariantName/UVName_VariantName_MapName.png\n"
                "Off: UVName_VariantName_MapName.png (all in base folder)",
            "refresh_folders": "🔄 Refresh folders from project",
            "auto_creator": "🎲 Auto variant creator",
            "variants_label": "<b>Export variants:</b>",
            "add_variant": "➕ Create (A)",
            "remove_variant": "➖ Delete (R)",
            "move_up": "⬆ Up",
            "move_down": "⬇ Down",
            "select_variant_hint": "<b>Select a variant on the left or create a new one</b>",
            "tree_header": "Folders in project",
            "run_export": "🚀 EXPORT ALL VARIANTS (S)",
            "right_label_active": "Enabled folders for:",
            "right_label_global_hint": "(🌍 = in all variants)",
            "ctx_rename": "✏️ Rename",
            "ctx_duplicate": "📑 Duplicate (D)",
            "ctx_delete": "❌ Delete (R)",
            "ctx_make_global": "🌍 Make global (in all variants)",
            "ctx_remove_global": "🌍 Remove from global",
            "dlg_new_variant_title": "New variant",
            "dlg_new_variant_prompt": "Enter custom name (e.g. blue_1):",
            "dlg_rename_title": "Rename variant",
            "dlg_rename_prompt": "Enter new name:",
            "log_presets_loaded": "✅ Presets loaded: {n}",
            "log_presets_failed": "⚠ Failed to load presets: {e}",
            "log_config_loaded": "✅ Loaded {n} variants, global folders: {g}.",
            "log_config_load_error": "⚠ Config load error: {e}",
            "log_config_save_error": "⚠ Config save error: {e}",
            "log_variant_exists": "⚠ Variant '{name}' already exists.",
            "log_variant_created": "➕ Variant created: {name}",
            "log_variant_deleted": "➖ Variant '{name}' deleted.",
            "log_variant_renamed": "✏️ Variant '{old}' renamed to '{new}'",
            "log_variant_duplicated": "📑 Variant copy created: {name}",
            "log_global_removed": "🌍 '{path}' is no longer global.",
            "log_global_added": "🌍 '{path}' is now global for all variants.",
            "log_global_click_hint": "ℹ️ '{path}' is global. Remove via RMB → 'Remove from global'.",
            "log_refresh_start": "🔄 Refreshing folders...",
            "log_project_not_open": "❌ Project is not open.",
            "log_project_not_open_short": "❌ Error: project is not open.",
            "log_ts_list": "   Texture sets: {ts}",
            "log_active_ts": "   Active TS: {ts}",
            "log_active_ts_err": "   ⚠ get_active_texture_set: {e}",
            "log_all_ts_err": "   ⚠ all_texture_sets: {e}",
            "log_root_nodes_err": "   ❌ get_root_nodes: {e}",
            "log_root_nodes_count": "   Root nodes: {n}",
            "log_empty_folders": "   ⚠ Empty. Make sure the project has Folder nodes at the top level.",
            "log_build_err": "   ⚠ build: {e}",
            "log_top_level_folders": "   Top-level folders: {n}",
            "log_export_start": "🚀 Start. Preset: {preset}",
            "log_global_count": "🌍 Global folders: {n}",
            "log_variant_processing": "--- Variant: {name} (folders: {n}, of them global: {g}) ---",
            "log_ts_exported": "  ✅ {ts} -> {path}",
            "log_ts_error": "  ❌ Error {ts}: {e}",
            "log_export_done": "🏁 All variants processed!",
            "log_no_preset": "❌ No export preset selected.",
            "log_no_folders_for_variation": "⚠ No folders in project for variation.",
            "log_auto_generated": "🎲 Auto generator: {new} new, {over} overwritten (axes: {axes}, global folders: {glob}).",
            "log_no_stack": "⚠ No stack and no Texture Set.",
            "log_active_stack_err": "⚠ get_active_stack: {e}",
            "log_get_stack_err": "⚠ tset.get_stack(): {e}",
            "log_root_layer_nodes_err": "⚠ get_root_layer_nodes({label}): {e}",
            "auto_window_title": "🎲 Auto variant creator",
            "auto_info": (
                "<b>How to use:</b><br>"
                "1. Double-click a folder on the left to add it as a 'variation axis'.<br>"
                "2. The <b>first</b> added folder is the <b>main axis</b> (e.g. <i>color</i>).<br>"
                "3. Following axes are applied in order (<i>skin</i>, then <i>other</i>, ...).<br>"
                "4. Change axis order with ⬆/⬇ arrows.<br>"
                "5. Click 'Generate'.<br><br>"
                "<span style='color:#2b579a;'>🌍 Folders marked 'global' in the main window "
                "are excluded from axes and automatically included in all variants.</span>"
            ),
            "auto_folders_label": "<b>Project folders:</b>",
            "auto_tree_header": "Folders",
            "auto_add_axis": "➡ Add as axis (double-click)",
            "auto_axes_label": "<b>Variation axes (top to bottom):</b>",
            "auto_remove_axis": "➖ Remove axis",
            "auto_cumulative": "Create intermediate levels  (black → black_skin1 → black_skin1_details1)",
            "auto_clear": "Clear existing variants before generation",
            "auto_generate": "🎲 GENERATE VARIANTS",
            "auto_global_suffix": "  🌍 (global)",
            "auto_axis_already_title": "Already added",
            "auto_axis_already_msg": "Folder '{path}' is already an axis.",
            "auto_axis_is_global_title": "This is a global folder",
            "auto_axis_is_global_msg": (
                "Folder '{path}' is marked as global (🌍) and included in all variants.\n\n"
                "Remove it from global folders in the main window (RMB on folder) "
                "if you want to use it as an axis."
            ),
            "auto_no_options_title": "No options",
            "auto_no_options_msg": (
                "Folder '{path}' contains no child folders.\n\n"
                "An axis must contain variant folders (e.g. black / white / green), "
                "not layers."
            ),
            "auto_no_axes_title": "No axes",
            "auto_no_axes_msg": "Add at least one axis folder (double-click).",
            "auto_axes_item": "{i}. {name}  ({n} options){suffix}",
            "auto_axes_item_suffix_main": "  [main]",
            "auto_preview_header": "Variants to be created: {n}",
            "auto_preview_global": "🌍 Global folders (always included): {n}",
            "auto_preview_item": "  • {name}",
            "auto_preview_more": "  … and {n} more",
        },
    }

    @classmethod
    def t(cls, key, **kw):
        text = cls.strings.get(cls.current, cls.strings["ru"]).get(key, key)
        if kw:
            try:
                text = text.format(**kw)
            except (KeyError, ValueError, IndexError):
                pass
        return text

    @classmethod
    def set_lang(cls, lang):
        if lang in cls.strings:
            cls.current = lang


class TrRegistry:
    """Хранит (widget, method, key) для перевода при смене языка."""

    def __init__(self):
        self._items = []

    def add(self, widget, method, key):
        self._items.append((widget, method, key))

    def retranslate(self):
        for widget, method, key in self._items:
            try:
                getattr(widget, method)(L.t(key))
            except Exception:
                pass


# ============================================================================
# ГЛАВНОЕ ОКНО
# ============================================================================
class VariantManagerDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumWidth(850)
        self.setMinimumHeight(650)
        self.setFocusPolicy(QtCore.Qt.StrongFocus)

        self.variants = {}
        self.global_folders = set()
        self.current_variant_name = None
        self.config_file = ""
        self.tr = TrRegistry()

        if substance_painter.project.is_open() and substance_painter.project.file_path():
            project_path = substance_painter.project.file_path()
            self.config_file = os.path.splitext(project_path)[0] + "_variants.json"
            if os.path.exists(self.config_file):
                try:
                    with open(self.config_file, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                    lang = data.get("language")
                    if lang in L.strings:
                        L.set_lang(lang)
                except Exception:
                    pass

        self.setWindowTitle(L.t("window_title"))

        main_layout = QtWidgets.QVBoxLayout(self)

        # --- БЛОК 1: Путь экспорта + язык ---
        path_layout = QtWidgets.QHBoxLayout()
        lbl_export = QtWidgets.QLabel(L.t("export_path"))
        self.tr.add(lbl_export, "setText", "export_path")
        path_layout.addWidget(lbl_export)

        self.export_path_input = QtWidgets.QLineEdit()
        if substance_painter.project.is_open() and substance_painter.project.file_path():
            project_path = substance_painter.project.file_path()
            self.export_path_input.setText(os.path.join(os.path.dirname(project_path), "exports"))
        path_layout.addWidget(self.export_path_input, 1)

        btn_browse = QtWidgets.QPushButton(L.t("browse"))
        self.tr.add(btn_browse, "setText", "browse")
        btn_browse.clicked.connect(self.browse_export_folder)
        path_layout.addWidget(btn_browse)

        lbl_lang = QtWidgets.QLabel(L.t("language"))
        self.tr.add(lbl_lang, "setText", "language")
        path_layout.addWidget(lbl_lang)

        self.lang_combo = QtWidgets.QComboBox()
        self.lang_combo.addItem("Русский", "ru")
        self.lang_combo.addItem("English", "en")
        idx = self.lang_combo.findData(L.current)
        if idx >= 0:
            self.lang_combo.setCurrentIndex(idx)
        self.lang_combo.currentIndexChanged.connect(self._on_language_changed)
        path_layout.addWidget(self.lang_combo)

        main_layout.addLayout(path_layout)

        # --- БЛОК 2: Пресет + Размер ---
        settings_layout = QtWidgets.QHBoxLayout()
        lbl_preset = QtWidgets.QLabel(L.t("preset"))
        self.tr.add(lbl_preset, "setText", "preset")
        settings_layout.addWidget(lbl_preset)

        self.preset_combo = QtWidgets.QComboBox()
        settings_layout.addWidget(self.preset_combo, 1)

        lbl_size = QtWidgets.QLabel(L.t("size"))
        self.tr.add(lbl_size, "setText", "size")
        settings_layout.addWidget(lbl_size)

        self.size_combo = QtWidgets.QComboBox()
        self.size_combo.addItem(L.t("size_from_preset"), None)
        for lbl, val in [("32", 5), ("64", 6), ("128", 7), ("256", 8), ("512", 9),
                         ("1024", 10), ("2048", 11), ("4096", 12), ("8192", 13)]:
            self.size_combo.addItem(lbl, val)
        settings_layout.addWidget(self.size_combo)
        main_layout.addLayout(settings_layout)

        # --- БЛОК 3: Доп. настройки ---
        extra_layout = QtWidgets.QHBoxLayout()
        self.chk_create_subfolders = QtWidgets.QCheckBox(L.t("create_subfolders"))
        self.chk_create_subfolders.setChecked(True)
        self.chk_create_subfolders.setToolTip(L.t("create_subfolders_tip"))
        self.tr.add(self.chk_create_subfolders, "setText", "create_subfolders")
        self.tr.add(self.chk_create_subfolders, "setToolTip", "create_subfolders_tip")
        extra_layout.addWidget(self.chk_create_subfolders)
        extra_layout.addStretch()
        main_layout.addLayout(extra_layout)

        # --- БЛОК 4: Обновление + автогенератор ---
        top_layout = QtWidgets.QHBoxLayout()
        btn_refresh = QtWidgets.QPushButton(L.t("refresh_folders"))
        self.tr.add(btn_refresh, "setText", "refresh_folders")
        btn_refresh.clicked.connect(self.refresh_folders)
        top_layout.addWidget(btn_refresh)

        btn_auto = QtWidgets.QPushButton(L.t("auto_creator"))
        self.tr.add(btn_auto, "setText", "auto_creator")
        btn_auto.setStyleSheet(
            "QPushButton { font-weight: bold; padding: 6px 10px; "
            "background-color: #4b8b3b; color: white; }")
        btn_auto.clicked.connect(self.open_auto_creator)
        top_layout.addWidget(btn_auto)

        top_layout.addStretch()
        main_layout.addLayout(top_layout)

        # --- БЛОК 5: Сплиттер ---
        splitter = QtWidgets.QSplitter(QtCore.Qt.Horizontal)

        left_widget = QtWidgets.QWidget()
        left_layout = QtWidgets.QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)
        lbl_variants = QtWidgets.QLabel(L.t("variants_label"))
        self.tr.add(lbl_variants, "setText", "variants_label")
        left_layout.addWidget(lbl_variants)

        self.variant_list = QtWidgets.QListWidget()
        self.variant_list.itemClicked.connect(self.on_variant_selected)
        self.variant_list.itemDoubleClicked.connect(self.rename_variant)
        self.variant_list.setContextMenuPolicy(QtCore.Qt.CustomContextMenu)
        self.variant_list.customContextMenuRequested.connect(self.show_context_menu)
        self.variant_list.setDragDropMode(QtWidgets.QAbstractItemView.InternalMove)
        self.variant_list.setFocusPolicy(QtCore.Qt.StrongFocus)
        left_layout.addWidget(self.variant_list)

        btn_layout = QtWidgets.QHBoxLayout()
        btn_add = QtWidgets.QPushButton(L.t("add_variant"))
        self.tr.add(btn_add, "setText", "add_variant")
        btn_add.clicked.connect(self.add_variant)
        btn_remove = QtWidgets.QPushButton(L.t("remove_variant"))
        self.tr.add(btn_remove, "setText", "remove_variant")
        btn_remove.clicked.connect(self.remove_variant)
        btn_layout.addWidget(btn_add)
        btn_layout.addWidget(btn_remove)
        left_layout.addLayout(btn_layout)

        sort_layout = QtWidgets.QHBoxLayout()
        btn_up = QtWidgets.QPushButton(L.t("move_up"))
        self.tr.add(btn_up, "setText", "move_up")
        btn_up.clicked.connect(self.move_variant_up)
        btn_down = QtWidgets.QPushButton(L.t("move_down"))
        self.tr.add(btn_down, "setText", "move_down")
        btn_down.clicked.connect(self.move_variant_down)
        sort_layout.addWidget(btn_up)
        sort_layout.addWidget(btn_down)
        left_layout.addLayout(sort_layout)
        splitter.addWidget(left_widget)

        right_widget = QtWidgets.QWidget()
        right_layout = QtWidgets.QVBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        self.right_label = QtWidgets.QLabel(L.t("select_variant_hint"))
        right_layout.addWidget(self.right_label)

        self.tree = QtWidgets.QTreeWidget()
        self.tree.setHeaderLabel(L.t("tree_header"))
        self.tr.add(self.tree, "setHeaderLabel", "tree_header")
        self.tree.itemChanged.connect(self.on_tree_item_changed)
        self.tree.setContextMenuPolicy(QtCore.Qt.CustomContextMenu)
        self.tree.customContextMenuRequested.connect(self.show_tree_context_menu)
        right_layout.addWidget(self.tree)

        splitter.addWidget(right_widget)
        splitter.setSizes([250, 600])
        main_layout.addWidget(splitter, 1)

        # --- БЛОК 6: Экспорт и лог ---
        self.btn_run = QtWidgets.QPushButton(L.t("run_export"))
        self.tr.add(self.btn_run, "setText", "run_export")
        self.btn_run.setStyleSheet(
            "QPushButton { font-weight: bold; padding: 12px; "
            "background-color: #2b579a; color: white; font-size: 14px; }")
        self.btn_run.clicked.connect(self.run_export)
        main_layout.addWidget(self.btn_run)

        self.log = QtWidgets.QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumHeight(120)
        main_layout.addWidget(self.log)

        self.setup_shortcuts()
        self.load_export_presets()
        if substance_painter.project.is_open():
            QtCore.QTimer.singleShot(100, self.refresh_folders)
            self.load_config()

    # ---------- Язык ----------
    def _on_language_changed(self):
        lang = self.lang_combo.currentData()
        if lang in L.strings and lang != L.current:
            L.set_lang(lang)
            self.retranslate()
            self.save_config()

    def retranslate(self):
        self.setWindowTitle(L.t("window_title"))
        self.tr.retranslate()
        self.size_combo.setItemText(0, L.t("size_from_preset"))
        self._update_right_label()

    def _update_right_label(self):
        if self.current_variant_name:
            self.right_label.setText(
                f"<b>{L.t('right_label_active')}</b> {self.current_variant_name} "
                f"<span style='color:#2b579a;'>{L.t('right_label_global_hint')}</span>")
        else:
            self.right_label.setText(L.t("select_variant_hint"))

    # ---------- Шорткаты ----------
    def setup_shortcuts(self):
        for key, handler in [
            ("A", self.add_variant),
            ("D", self.duplicate_variant),
            ("R", self.remove_variant),
            ("S", self.run_export),
        ]:
            sc = QtGui.QShortcut(QtGui.QKeySequence(key), self)
            sc.setContext(QtCore.Qt.WindowShortcut)
            sc.activated.connect(handler)

    def _in_text_input(self) -> bool:
        fw = QtWidgets.QApplication.focusWidget()
        return isinstance(fw, (QtWidgets.QLineEdit, QtWidgets.QPlainTextEdit, QtWidgets.QTextEdit))

    # ---------- Лог ----------
    def log_msg(self, msg):
        self.log.appendPlainText(msg)
        self.log.verticalScrollBar().setValue(self.log.verticalScrollBar().maximum())

    # ---------- Пути / пресеты ----------
    def browse_export_folder(self):
        folder = QtWidgets.QFileDialog.getExistingDirectory(self, L.t("browse_folder_title"))
        if folder:
            self.export_path_input.setText(folder)

    def load_export_presets(self):
        self.preset_combo.clear()
        try:
            for shelf in substance_painter.resource.Shelves.all():
                try:
                    presets_dir = os.path.join(shelf.path(), "export-presets")
                    if not os.path.isdir(presets_dir):
                        continue
                    for filename in os.listdir(presets_dir):
                        if not filename.endswith(".spexp"):
                            continue
                        preset_name = os.path.splitext(filename)[0]
                        rid = substance_painter.resource.ResourceID(
                            context=shelf.name(), name=preset_name)
                        self.preset_combo.addItem(preset_name, rid.url())
                except Exception:
                    continue

            idx = self.preset_combo.findText("PBR Metallic Roughness")
            self.preset_combo.setCurrentIndex(idx if idx >= 0 else 0)
            self.log_msg(L.t("log_presets_loaded", n=self.preset_combo.count()))
        except Exception as e:
            self.log_msg(L.t("log_presets_failed", e=e))

    # ---------- Конфиг ----------
    def load_config(self):
        if not self.config_file or not os.path.exists(self.config_file):
            return
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.variants = data.get("variants", {})
            self.global_folders = set(data.get("global_folders", []))
            if "export_path" in data:
                self.export_path_input.setText(data["export_path"])
            if "preset_name" in data:
                idx = self.preset_combo.findText(data["preset_name"])
                if idx >= 0:
                    self.preset_combo.setCurrentIndex(idx)
            if "size_log2" in data:
                idx = self.size_combo.findData(data["size_log2"])
                if idx >= 0:
                    self.size_combo.setCurrentIndex(idx)
            if "create_subfolders" in data:
                self.chk_create_subfolders.setChecked(data["create_subfolders"])
            if "language" in data:
                lang = data["language"]
                if lang in L.strings and lang != L.current:
                    L.set_lang(lang)
                    idx = self.lang_combo.findData(lang)
                    if idx >= 0:
                        self.lang_combo.blockSignals(True)
                        self.lang_combo.setCurrentIndex(idx)
                        self.lang_combo.blockSignals(False)
                    self.retranslate()
            self.update_variant_list_ui()
            self.log_msg(L.t("log_config_loaded",
                             n=len(self.variants), g=len(self.global_folders)))
        except Exception as e:
            self.log_msg(L.t("log_config_load_error", e=e))

    def save_config(self):
        if not self.config_file:
            return
        data = {
            "variants": self.variants,
            "global_folders": sorted(self.global_folders),
            "export_path": self.export_path_input.text().strip(),
            "preset_name": self.preset_combo.currentText(),
            "size_log2": self.size_combo.currentData(),
            "create_subfolders": self.chk_create_subfolders.isChecked(),
            "language": L.current,
        }
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            self.log_msg(L.t("log_config_save_error", e=e))

    # ---------- Список вариантов ----------
    def update_variant_list_ui(self):
        self.variant_list.clear()
        for name in self.variants.keys():
            self.variant_list.addItem(name)

    def _replace_variant_key(self, old, new):
        self.variants = {(new if k == old else k): v for k, v in self.variants.items()}

    def add_variant(self):
        if self._in_text_input():
            return
        text, ok = QtWidgets.QInputDialog.getText(self, L.t("dlg_new_variant_title"),
                                                  L.t("dlg_new_variant_prompt"))
        if not (ok and text):
            return
        if text in self.variants:
            self.log_msg(L.t("log_variant_exists", name=text))
            return
        self.variants[text] = []
        self.update_variant_list_ui()
        self.variant_list.setCurrentRow(self.variant_list.count() - 1)
        self.on_variant_selected()
        self.log_msg(L.t("log_variant_created", name=text))

    def remove_variant(self):
        if self._in_text_input():
            return
        item = self.variant_list.currentItem()
        if not item:
            return
        name = item.text()
        del self.variants[name]
        self.update_variant_list_ui()
        self.current_variant_name = None
        self.tree.clear()
        self._update_right_label()
        self.save_config()
        self.log_msg(L.t("log_variant_deleted", name=name))

    def rename_variant(self, item):
        old_name = item.text()
        text, ok = QtWidgets.QInputDialog.getText(self, L.t("dlg_rename_title"),
                                                  L.t("dlg_rename_prompt"), text=old_name)
        if not (ok and text and text != old_name):
            return
        if text in self.variants:
            self.log_msg(L.t("log_variant_exists", name=text))
            return
        self._replace_variant_key(old_name, text)
        self.current_variant_name = text
        self.update_variant_list_ui()
        items = self.variant_list.findItems(text, QtCore.Qt.MatchExactly)
        if items:
            self.variant_list.setCurrentItem(items[0])
        self.save_config()
        self.log_msg(L.t("log_variant_renamed", old=old_name, new=text))

    def duplicate_variant(self):
        if self._in_text_input():
            return
        item = self.variant_list.currentItem()
        if not item:
            return
        old_name = item.text()
        new_name, n = f"{old_name}_copy", 1
        while new_name in self.variants:
            new_name = f"{old_name}_copy{n}"
            n += 1

        new_variants = {}
        for k, v in self.variants.items():
            new_variants[k] = v
            if k == old_name:
                new_variants[new_name] = list(v)
        self.variants = new_variants
        self.update_variant_list_ui()

        items = self.variant_list.findItems(new_name, QtCore.Qt.MatchExactly)
        if items:
            self.variant_list.setCurrentItem(items[0])
            self.on_variant_selected()
        self.save_config()
        self.log_msg(L.t("log_variant_duplicated", name=new_name))

    def _move_variant(self, delta):
        row = self.variant_list.currentRow()
        new_row = row + delta
        if 0 <= new_row < self.variant_list.count() and row != -1:
            item = self.variant_list.takeItem(row)
            self.variant_list.insertItem(new_row, item)
            self.variant_list.setCurrentRow(new_row)
            self.sync_variants_order()

    def move_variant_up(self):
        self._move_variant(-1)

    def move_variant_down(self):
        self._move_variant(1)

    def sync_variants_order(self):
        self.variants = {self.variant_list.item(i).text(): self.variants[self.variant_list.item(i).text()]
                         for i in range(self.variant_list.count())}
        self.save_config()

    def show_context_menu(self, pos):
        item = self.variant_list.itemAt(pos)
        if not item:
            return
        self.variant_list.setCurrentItem(item)
        menu = QtWidgets.QMenu(self)
        a_ren = menu.addAction(L.t("ctx_rename"))
        a_dup = menu.addAction(L.t("ctx_duplicate"))
        a_del = menu.addAction(L.t("ctx_delete"))
        a_ren.triggered.connect(lambda: self.rename_variant(item))
        a_dup.triggered.connect(self.duplicate_variant)
        a_del.triggered.connect(self.remove_variant)
        menu.exec(self.variant_list.mapToGlobal(pos))

    # ---------- Дерево ----------
    def get_root_nodes(self, stack=None):
        if stack is None:
            tset = None
            try:
                stack = substance_painter.textureset.get_active_stack()
                if stack is not None:
                    try:
                        tset = stack.material()
                    except Exception:
                        tset = None
            except Exception as e:
                self.log_msg(L.t("log_active_stack_err", e=e))
                stack = None

            if tset is None:
                try:
                    all_ts = substance_painter.textureset.all_texture_sets()
                    tset = all_ts[0] if all_ts else None
                except Exception:
                    tset = None

            if tset is None:
                self.log_msg(L.t("log_no_stack"))
                return []
            try:
                stack = tset.get_stack()
            except Exception as e:
                self.log_msg(L.t("log_get_stack_err", e=e))
                stack = None

        attempts = []
        if stack is not None:
            attempts.append(("stack", stack))
        try:
            all_ts = substance_painter.textureset.all_texture_sets()
            if all_ts:
                attempts.append(("first_tset", all_ts[0]))
        except Exception:
            pass

        for label, arg in attempts:
            if arg is None:
                continue
            try:
                nodes = substance_painter.layerstack.get_root_layer_nodes(arg)
                if nodes:
                    return nodes
            except Exception as e:
                self.log_msg(L.t("log_root_layer_nodes_err", label=label, e=e))

        return []

    @staticmethod
    def _is_folder(node):
        try:
            ntype = node.type()
        except Exception:
            ntype = None

        folder_markers = []
        for mod_attr in ("NodeType", "LayerNodeType"):
            enum_cls = getattr(substance_painter.layerstack, mod_attr, None)
            if enum_cls is None:
                continue
            for name in ("Folder", "folder", "FOLDER", "Group", "group"):
                v = getattr(enum_cls, name, None)
                if v is not None:
                    folder_markers.append(v)

        if ntype is not None:
            if ntype in folder_markers:
                return True
            if isinstance(ntype, str) and ntype.lower() in ("folder", "group"):
                return True

        try:
            sl = getattr(node, "sub_layers", None)
            if sl is None:
                return False
            if callable(sl):
                return True
            if isinstance(sl, (list, tuple)):
                return True
        except Exception:
            pass
        return False

    def get_node_name(self, node):
        for attr in ("name", "get_name", "label", "get_label"):
            try:
                v = getattr(node, attr, None)
                if v is None:
                    continue
                return v() if callable(v) else v
            except Exception:
                continue
        return "Unknown"

    def refresh_folders(self):
        self.log_msg(L.t("log_refresh_start"))

        if not substance_painter.project.is_open():
            self.log_msg(L.t("log_project_not_open"))
            return

        try:
            all_ts = substance_painter.textureset.all_texture_sets()
            self.log_msg(L.t("log_ts_list", ts=[str(t) for t in all_ts]))
            try:
                active = substance_painter.textureset.get_active_texture_set()
                self.log_msg(L.t("log_active_ts", ts=active))
            except Exception as e:
                self.log_msg(L.t("log_active_ts_err", e=e))
        except Exception as e:
            self.log_msg(L.t("log_all_ts_err", e=e))
            return

        self.tree.blockSignals(True)
        self.tree.clear()

        try:
            root_nodes = self.get_root_nodes()
        except Exception as e:
            self.log_msg(L.t("log_root_nodes_err", e=e))
            self.tree.blockSignals(False)
            return

        self.log_msg(L.t("log_root_nodes_count", n=len(root_nodes)))
        if not root_nodes:
            self.log_msg(L.t("log_empty_folders"))
            self.tree.blockSignals(False)
            return

        def build(node, parent, path=""):
            try:
                if not self._is_folder(node):
                    return
                name = self.get_node_name(node)
                cur_path = f"{path}/{name}" if path else name
                item = QtWidgets.QTreeWidgetItem(parent)
                item.setText(0, name)
                item.setData(0, QtCore.Qt.UserRole, cur_path)
                item.setFlags(item.flags() | QtCore.Qt.ItemIsUserCheckable)
                item.setCheckState(0, QtCore.Qt.Unchecked)
                for child in node.sub_layers():
                    build(child, item, cur_path)
            except Exception as e:
                self.log_msg(L.t("log_build_err", e=e))

        for node in root_nodes:
            build(node, self.tree)

        self.tree.expandAll()
        self.tree.blockSignals(False)
        self.log_msg(L.t("log_top_level_folders", n=self.tree.topLevelItemCount()))
        self.load_variant_checkboxes()

    def on_variant_selected(self):
        item = self.variant_list.currentItem()
        if not item:
            return
        self.current_variant_name = item.text()
        self.load_variant_checkboxes()

    def load_variant_checkboxes(self):
        if not self.current_variant_name:
            return
        self.tree.blockSignals(True)
        active = set(self.variants.get(self.current_variant_name, []))
        self._update_right_label()

        def set_checks(item):
            path = item.data(0, QtCore.Qt.UserRole)
            if path in self.global_folders or path in active:
                item.setCheckState(0, QtCore.Qt.Checked)
            else:
                item.setCheckState(0, QtCore.Qt.Unchecked)
            if path in self.global_folders:
                item.setForeground(0, QtGui.QBrush(QtGui.QColor("#2b579a")))
            else:
                item.setForeground(0, QtGui.QBrush())
            for i in range(item.childCount()):
                set_checks(item.child(i))

        for i in range(self.tree.topLevelItemCount()):
            set_checks(self.tree.topLevelItem(i))
        self.tree.blockSignals(False)

    def show_tree_context_menu(self, pos):
        item = self.tree.itemAt(pos)
        if not item:
            return
        path = item.data(0, QtCore.Qt.UserRole)
        if not path:
            return
        is_global = path in self.global_folders

        menu = QtWidgets.QMenu(self)
        act_toggle = menu.addAction(
            L.t("ctx_remove_global") if is_global else L.t("ctx_make_global"))
        act_toggle.triggered.connect(lambda: self._toggle_global(item, path))
        menu.exec(self.tree.mapToGlobal(pos))

    def _toggle_global(self, item, path):
        if path in self.global_folders:
            self.global_folders.discard(path)
            self.log_msg(L.t("log_global_removed", path=path))
        else:
            self.global_folders.add(path)
            for v in self.variants.values():
                while path in v:
                    v.remove(path)
            self.log_msg(L.t("log_global_added", path=path))
        self.save_config()
        self.load_variant_checkboxes()

    def on_tree_item_changed(self, item, column):
        if not self.current_variant_name:
            return
        path = item.data(0, QtCore.Qt.UserRole)
        if not path:
            return

        if path in self.global_folders:
            self.tree.blockSignals(True)
            item.setCheckState(0, QtCore.Qt.Checked)
            self.tree.blockSignals(False)
            self.log_msg(L.t("log_global_click_hint", path=path))
            return

        active = []

        def collect(ti):
            if ti.checkState(0) == QtCore.Qt.Checked:
                p = ti.data(0, QtCore.Qt.UserRole)
                if p:
                    active.append(p)
            for i in range(ti.childCount()):
                collect(ti.child(i))

        for i in range(self.tree.topLevelItemCount()):
            collect(self.tree.topLevelItem(i))
        self.variants[self.current_variant_name] = active
        self.save_config()

    # ---------- Авто-создатель ----------
    def open_auto_creator(self):
        if not substance_painter.project.is_open():
            self.log_msg(L.t("log_project_not_open_short"))
            return
        if not self.get_root_nodes():
            self.log_msg(L.t("log_no_folders_for_variation"))
            return
        dlg = AutoVariantDialog(manager=self, parent=self)
        dlg.exec()

    # ---------- Экспорт ----------
    def run_export(self):
        if self._in_text_input():
            return
        if not substance_painter.project.is_open() or not self.variants:
            return

        base_path = self.export_path_input.text().strip()
        os.makedirs(base_path, exist_ok=True)

        preset_url = self.preset_combo.currentData()
        if not preset_url:
            self.log_msg(L.t("log_no_preset"))
            return

        size_log2 = self.size_combo.currentData()
        create_subfolders = self.chk_create_subfolders.isChecked()
        self.save_config()
        self.log_msg(L.t("log_export_start", preset=self.preset_combo.currentText()))
        if self.global_folders:
            self.log_msg(L.t("log_global_count", n=len(self.global_folders)))

        texture_sets = substance_painter.textureset.all_texture_sets()
        if not texture_sets:
            return

        for variant_name, active_folders in self.variants.items():
            combined = set(active_folders) | self.global_folders
            self.log_msg(L.t("log_variant_processing",
                             name=variant_name, n=len(combined),
                             g=len(self.global_folders)))
            QtWidgets.QApplication.processEvents()

            for ts in texture_sets:
                QtWidgets.QApplication.processEvents()
                try:
                    stack = ts.get_stack()
                    self.apply_visibility_to_stack(stack, combined)

                    output_dir = os.path.join(base_path, variant_name) if create_subfolders else base_path
                    os.makedirs(output_dir, exist_ok=True)

                    temp_dir = os.path.join(base_path, f"__temp_{ts.name()}")
                    shutil.rmtree(temp_dir, ignore_errors=True)

                    self.export_textures(ts, temp_dir, preset_url, size_log2)
                    self._rename_and_move(temp_dir, output_dir, ts.name(), variant_name)
                    shutil.rmtree(temp_dir, ignore_errors=True)

                    self.log_msg(L.t("log_ts_exported", ts=ts.name(), path=output_dir))
                except Exception as e:
                    self.log_msg(L.t("log_ts_error", ts=ts.name(), e=e))

        self.log_msg(L.t("log_export_done"))

    def _rename_and_move(self, src_dir, dst_dir, uv_name, variant_name):
        """<UV>_<Map>.png -> <UV>_<Variant>_<Map>.png (суффикс карты в конце)."""
        if not os.path.isdir(src_dir):
            return
        prefix = uv_name + "_"
        for fname in os.listdir(src_dir):
            src = os.path.join(src_dir, fname)
            if not os.path.isfile(src):
                continue
            name_part, ext = os.path.splitext(fname)
            if name_part.startswith(prefix):
                name_part = name_part[len(prefix):]
            elif name_part == uv_name:
                name_part = ""
            new_name = f"{uv_name}_{variant_name}_{name_part}{ext}" if name_part \
                       else f"{uv_name}_{variant_name}{ext}"
            shutil.move(src, os.path.join(dst_dir, new_name))

    def apply_visibility_to_stack(self, stack, active_folders):
        root_nodes = self.get_root_nodes(stack)
        if not root_nodes:
            return

        def set_vis(node, path):
            if not self._is_folder(node):
                return
            name = self.get_node_name(node)
            node_path = f"{path}/{name}" if path else name
            visible = any(
                node_path == ap or node_path.startswith(ap + "/") or ap.startswith(node_path + "/")
                for ap in active_folders
            )
            try:
                node.set_visible(visible)
            except Exception:
                pass
            for child in node.sub_layers():
                set_vis(child, node_path)

        for node in root_nodes:
            set_vis(node, "")

    def export_textures(self, texture_set, export_path, preset_url, size_log2):
        os.makedirs(export_path, exist_ok=True)
        if not isinstance(preset_url, str) or not preset_url:
            raise RuntimeError(f"Invalid preset URL: {preset_url}")

        export_params = {"paddingAlgorithm": "infinite"}
        if size_log2 is not None:
            export_params["sizeLog2"] = size_log2

        config = {
            "exportShaderParams": False,
            "exportPath": export_path,
            "exportList": [{"rootPath": str(texture_set)}],
            "defaultExportPreset": preset_url,
            "exportPresets": [{"name": "default", "maps": []}],
            "exportParameters": [{"parameters": export_params}],
        }
        result = substance_painter.export.export_project_textures(config)
        if result.status != substance_painter.export.ExportStatus.Success:
            raise RuntimeError(result.message)


# ============================================================================
# ДИАЛОГ АВТО-СОЗДАТЕЛЯ
# ============================================================================
class AutoVariantDialog(QtWidgets.QDialog):
    """Автоматический создатель вариантов по осям-папкам."""

    def __init__(self, manager: VariantManagerDialog, parent=None):
        super().__init__(parent)
        self.setWindowTitle(L.t("auto_window_title"))
        self.setMinimumSize(900, 650)
        self.manager = manager

        self.axes = []

        layout = QtWidgets.QVBoxLayout(self)

        info = QtWidgets.QLabel(L.t("auto_info"))
        info.setWordWrap(True)
        layout.addWidget(info)

        splitter = QtWidgets.QSplitter(QtCore.Qt.Horizontal)

        left = QtWidgets.QWidget()
        left_l = QtWidgets.QVBoxLayout(left)
        left_l.setContentsMargins(0, 0, 0, 0)
        left_l.addWidget(QtWidgets.QLabel(L.t("auto_folders_label")))

        self.tree = QtWidgets.QTreeWidget()
        self.tree.setHeaderLabel(L.t("auto_tree_header"))
        self.tree.itemDoubleClicked.connect(self._add_selected_axis)
        left_l.addWidget(self.tree)

        btn_add_axis = QtWidgets.QPushButton(L.t("auto_add_axis"))
        btn_add_axis.clicked.connect(self._add_selected_axis)
        left_l.addWidget(btn_add_axis)

        splitter.addWidget(left)

        right = QtWidgets.QWidget()
        right_l = QtWidgets.QVBoxLayout(right)
        right_l.setContentsMargins(0, 0, 0, 0)
        right_l.addWidget(QtWidgets.QLabel(L.t("auto_axes_label")))

        self.axes_list = QtWidgets.QListWidget()
        right_l.addWidget(self.axes_list)

        axes_btns = QtWidgets.QHBoxLayout()
        btn_up = QtWidgets.QPushButton("⬆")
        btn_up.clicked.connect(lambda: self._move_axis(-1))
        btn_down = QtWidgets.QPushButton("⬇")
        btn_down.clicked.connect(lambda: self._move_axis(1))
        btn_remove = QtWidgets.QPushButton(L.t("auto_remove_axis"))
        btn_remove.clicked.connect(self._remove_axis)
        axes_btns.addWidget(btn_up)
        axes_btns.addWidget(btn_down)
        axes_btns.addWidget(btn_remove)
        right_l.addLayout(axes_btns)

        splitter.addWidget(right)
        splitter.setSizes([450, 450])
        layout.addWidget(splitter, 1)

        self.chk_cumulative = QtWidgets.QCheckBox(L.t("auto_cumulative"))
        self.chk_cumulative.setChecked(True)
        self.chk_cumulative.stateChanged.connect(self._update_preview)
        layout.addWidget(self.chk_cumulative)

        self.chk_clear = QtWidgets.QCheckBox(L.t("auto_clear"))
        self.chk_clear.setChecked(False)
        layout.addWidget(self.chk_clear)

        self.preview = QtWidgets.QPlainTextEdit()
        self.preview.setReadOnly(True)
        self.preview.setMaximumHeight(120)
        layout.addWidget(self.preview)

        btn_gen = QtWidgets.QPushButton(L.t("auto_generate"))
        btn_gen.setStyleSheet(
            "QPushButton { font-weight: bold; padding: 12px; "
            "background-color: #2b579a; color: white; font-size: 14px; }")
        btn_gen.clicked.connect(self._generate)
        layout.addWidget(btn_gen)

        self._populate_tree()
        self._update_preview()

    def _populate_tree(self):
        root_nodes = self.manager.get_root_nodes()
        if not root_nodes:
            return

        def build(node, parent, path=""):
            if not self.manager._is_folder(node):
                return
            name = self.manager.get_node_name(node)
            cur_path = f"{path}/{name}" if path else name
            item = QtWidgets.QTreeWidgetItem(parent)
            item.setText(0, name)
            item.setData(0, QtCore.Qt.UserRole, cur_path)
            if cur_path in self.manager.global_folders:
                item.setForeground(0, QtGui.QBrush(QtGui.QColor("#2b579a")))
                item.setText(0, f"{name}{L.t('auto_global_suffix')}")
            for child in node.sub_layers():
                build(child, item, cur_path)

        for node in root_nodes:
            build(node, self.tree)
        self.tree.expandAll()

    def _find_node_by_path(self, path):
        root_nodes = self.manager.get_root_nodes()

        def walk(node, cur_path):
            if not self.manager._is_folder(node):
                return None
            name = self.manager.get_node_name(node)
            this_path = f"{cur_path}/{name}" if cur_path else name
            if this_path == path:
                return node
            for child in node.sub_layers():
                r = walk(child, this_path)
                if r is not None:
                    return r
            return None

        for root in root_nodes:
            r = walk(root, "")
            if r is not None:
                return r
        return None

    def _add_selected_axis(self):
        item = self.tree.currentItem()
        if not item:
            return
        path = item.data(0, QtCore.Qt.UserRole)
        if not path:
            return

        if path in self.manager.global_folders:
            QtWidgets.QMessageBox.information(
                self, L.t("auto_axis_is_global_title"),
                L.t("auto_axis_is_global_msg", path=path))
            return

        if any(a["path"] == path for a in self.axes):
            QtWidgets.QMessageBox.information(
                self, L.t("auto_axis_already_title"),
                L.t("auto_axis_already_msg", path=path))
            return

        node = self._find_node_by_path(path)
        if node is None:
            return

        child_folders = [c for c in node.sub_layers() if self.manager._is_folder(c)]
        if not child_folders:
            QtWidgets.QMessageBox.warning(
                self, L.t("auto_no_options_title"),
                L.t("auto_no_options_msg", path=path))
            return

        options = []
        for child in child_folders:
            cname = self.manager.get_node_name(child)
            options.append((cname, f"{path}/{cname}"))

        self.axes.append({
            "path": path,
            "name": item.text(0),
            "options": options,
        })
        self._refresh_axes_list()
        self._update_preview()

    def _refresh_axes_list(self):
        self.axes_list.clear()
        for i, axis in enumerate(self.axes):
            suffix = L.t("auto_axes_item_suffix_main") if i == 0 else ""
            self.axes_list.addItem(L.t("auto_axes_item",
                                       i=i + 1, name=axis["name"],
                                       n=len(axis["options"]), suffix=suffix))

    def _move_axis(self, delta):
        row = self.axes_list.currentRow()
        new_row = row + delta
        if row != -1 and 0 <= new_row < len(self.axes):
            self.axes[row], self.axes[new_row] = self.axes[new_row], self.axes[row]
            self._refresh_axes_list()
            self.axes_list.setCurrentRow(new_row)
            self._update_preview()

    def _remove_axis(self):
        row = self.axes_list.currentRow()
        if row >= 0:
            del self.axes[row]
            self._refresh_axes_list()
            self._update_preview()

    def _cartesian(self, axes):
        if not axes:
            return []
        return list(itertools.product(*[a["options"] for a in axes]))

    def _compute_combinations(self):
        if not self.axes:
            return []

        results = []
        if self.chk_cumulative.isChecked():
            for k in range(1, len(self.axes) + 1):
                for combo in self._cartesian(self.axes[:k]):
                    names = [leaf for leaf, _ in combo]
                    folders = [full for _, full in combo]
                    results.append(("_".join(names), folders))
        else:
            for combo in self._cartesian(self.axes):
                names = [leaf for leaf, _ in combo]
                folders = [full for _, full in combo]
                results.append(("_".join(names), folders))

        return results

    def _update_preview(self):
        combos = self._compute_combinations()
        seen = {}
        for name, folders in combos:
            if name in seen:
                n = 1
                new_name = f"{name}_{n}"
                while new_name in seen:
                    n += 1
                    new_name = f"{name}_{n}"
                seen[new_name] = folders
            else:
                seen[name] = folders

        lines = [L.t("auto_preview_header", n=len(seen))]
        if self.manager.global_folders:
            lines.append(L.t("auto_preview_global", n=len(self.manager.global_folders)))
        for name in list(seen.keys())[:25]:
            lines.append(L.t("auto_preview_item", name=name))
        if len(seen) > 25:
            lines.append(L.t("auto_preview_more", n=len(seen) - 25))
        self.preview.setPlainText("\n".join(lines))

    def _generate(self):
        if not self.axes:
            QtWidgets.QMessageBox.warning(
                self, L.t("auto_no_axes_title"), L.t("auto_no_axes_msg"))
            return

        combos = self._compute_combinations()
        if not combos:
            return

        final = {}
        for name, folders in combos:
            if name in final:
                n = 1
                new_name = f"{name}_{n}"
                while new_name in final:
                    n += 1
                    new_name = f"{name}_{n}"
                final[new_name] = folders
            else:
                final[name] = folders

        if self.chk_clear.isChecked():
            self.manager.variants.clear()

        count_new = count_over = 0
        for name, folders in final.items():
            if name in self.manager.variants:
                count_over += 1
            else:
                count_new += 1
            self.manager.variants[name] = folders

        self.manager.update_variant_list_ui()
        self.manager.save_config()
        self.manager.log_msg(L.t("log_auto_generated",
                                 new=count_new, over=count_over,
                                 axes=len(self.axes),
                                 glob=len(self.manager.global_folders)))
        self.accept()


# ============================================================================
# ТОЧКИ ВХОДА ПЛАГИНА
# ============================================================================
def start_plugin():
    action = QtGui.QAction("Variant Manager")
    action.triggered.connect(show_dialog)
    substance_painter.ui.add_action(substance_painter.ui.ApplicationMenu.File, action)
    plugin_widgets.append(action)


def show_dialog():
    try:
        dialog = VariantManagerDialog(substance_painter.ui.get_main_window())
        dialog.show()
        plugin_widgets.append(dialog)
    except Exception as e:
        QtWidgets.QMessageBox.critical(
            None, "Plugin error / Ошибка плагина",
            f"Failed to open window / Не удалось открыть окно:\n{e}\n\n"
            f"See Python console / Подробности в консоли Python.")
        print(traceback.format_exc())


def close_plugin():
    global plugin_widgets
    for w in plugin_widgets:
        substance_painter.ui.delete_ui_element(w)
    plugin_widgets.clear()


if __name__ == "__main__":
    start_plugin()