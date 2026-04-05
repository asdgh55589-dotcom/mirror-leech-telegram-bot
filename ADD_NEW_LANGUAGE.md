# How to Add a New Language to Mirror-Leech-Telegram-Bot

This guide explains how to add support for a new language to the bot.

## Current Supported Languages

- **English (en)**: Default language
- **Arabic (ar)**: العربية

## Steps to Add a New Language

### Step 1: Create Translation File

The translation system is located in `/workspace/bot/helper/ext_utils/translations.py`.

### Step 2: Add Language Code

In the `AVAILABLE_LANGUAGES` dictionary, add your new language:

```python
AVAILABLE_LANGUAGES = {
    'en': 'English',
    'ar': 'العربية',
    'fr': 'Français',  # Example: French
    'es': 'Español',   # Example: Spanish
}
```

### Step 3: Create Translation Dictionary

Create a new dictionary for your language following the pattern of `ARABIC_TRANSLATIONS`:

```python
FRENCH_TRANSLATIONS = {
    # Help command strings
    'help_string': """
NOTE: Essayez chaque commande sans argument pour plus de détails.
/{MirrorCommand}: Démarrer le miroir vers le cloud.
...
""",

    # Mirror help messages
    'mirror_main': """<b>Envoyer le lien avec la ligne de commande ou </b>
...
""",

    # ... all other keys
}
```

### Step 4: Update get_translation Function

Modify the `get_translation` function to support your new language:

```python
def get_translation(key, lang='en', **kwargs):
    if lang == 'ar':
        translation = ARABIC_TRANSLATIONS.get(key, '')
    elif lang == 'fr':  # Add your language
        translation = FRENCH_TRANSLATIONS.get(key, '')
    elif lang == 'es':  # Another example
        translation = SPANISH_TRANSLATIONS.get(key, '')
    else:
        # For English, use original help_messages
        from . import help_messages as hm
        key_map = {...}
        attr_name = key_map.get(key, key)
        translation = getattr(hm, attr_name, key)
    
    if not translation:
        translation = key
    
    # Format if kwargs provided
    if kwargs and isinstance(translation, str):
        try:
            translation = translation.format(**kwargs)
        except KeyError:
            pass
    
    return translation
```

## Required Translation Keys

You must provide translations for all these keys:

### Main Help Strings
- `help_string` - Main help command output
- `mirror_main` - Mirror command help
- `yt_main` - YouTube-DL help
- `clone_main` - Clone command help

### Argument Descriptions
- `new_name` - New name argument (-n)
- `multi_link` - Multi-link argument (-i)
- `same_dir` - Same directory argument (-m)
- `thumb` - Thumbnail argument (-t)
- `split_size` - Split size argument (-sp)
- `upload` - Upload destination argument (-up)
- `user_download` - User download explanation
- `rcf` - Rclone flags argument (-rcf)
- `bulk` - Bulk download argument (-b)
- `rlone_dl` - Rclone download explanation
- `extract_zip` - Extract/Zip arguments (-e, -z)
- `join` - Join files argument (-j)
- `tg_links` - Telegram links explanation
- `sample_video` - Sample video argument (-sv)
- `screenshot` - Screenshot argument (-ss)
- `seed` - Torrent seed argument (-d)
- `zip_arg` - Zip argument (-z)
- `qual` - Quality buttons (-s)
- `yt_opt` - YT-DLP options (-opt)
- `convert_media` - Convert media arguments (-ca, -cv)
- `force_start` - Force start arguments (-f, -fd, -fu)
- `gdrive` - Google Drive explanation
- `rclone_cl` - Rclone clone explanation
- `name_sub` - Name substitution (-ns)
- `transmission` - Telegram transmission (-hl, -ut, -bt)
- `thumbnail_layout` - Thumbnail layout (-tl)
- `leech_as` - Leech as document/media (-doc, -med)
- `ffmpeg_cmds` - FFmpeg commands (-ff)

### User Settings
- `user_settings_LEECH_SPLIT_SIZE`
- `user_settings_LEECH_DUMP_CHAT`
- `user_settings_LEECH_FILENAME_PREFIX`
- `user_settings_THUMBNAIL_LAYOUT`
- `user_settings_RCLONE_PATH`
- `user_settings_RCLONE_FLAGS`
- `user_settings_GDRIVE_ID`
- `user_settings_INDEX_URL`
- `user_settings_UPLOAD_PATHS`
- `user_settings_EXCLUDED_EXTENSIONS`
- `user_settings_INCLUDED_EXTENSIONS`
- `user_settings_NAME_SUBSTITUTE`
- `user_settings_YT_DLP_OPTIONS`
- `user_settings_FFMPEG_CMDS`
- `user_settings_CLONE_DUMP_CHATS`

### RSS Help
- `rss_help`

### Button Labels
- `btn_back` - Back button
- `btn_close` - Close button
- `yes` - Yes
- `no` - No

## Important Notes

1. **HTML Tags**: Keep HTML tags like `<b>`, `<code>`, `<a href='...'>` intact in your translations
2. **Placeholders**: Keep placeholders like `{MirrorCommand}`, `{LeechCommand}` etc. unchanged
3. **Code Examples**: Keep command examples and technical terms in English when appropriate
4. **Escaping**: Use raw strings (r"""...""") for content with backslashes
5. **Formatting**: Maintain the same structure as the English version

## Testing Your Translation

After adding your language:

1. Check syntax: `python3 -m py_compile bot/helper/ext_utils/translations.py`
2. Test imports work correctly
3. Verify all keys are present
4. Test the bot with the new language selected

## Example: Adding French

Here's a minimal example of adding French:

```python
# In AVAILABLE_LANGUAGES
'fr': 'Français',

# Create dictionary
FRENCH_TRANSLATIONS = {
    'help_string': """
NOTE: Essayez chaque commande sans argument...
/{MirrorCommand}: Démarrer le miroir...
...
""",
    'btn_back': 'Retour',
    'btn_close': 'Fermer',
    'yes': 'Oui',
    'no': 'Non',
    # ... all other keys
}

# Update get_translation function
def get_translation(key, lang='en', **kwargs):
    if lang == 'fr':
        translation = FRENCH_TRANSLATIONS.get(key, '')
    # ... rest of function
```

## Integration with Bot Settings

To allow users to select their language, you'll need to:

1. Add language selection to user settings (`bot/modules/users_settings.py`)
2. Store user language preference in database
3. Use `get_translation()` throughout the bot instead of hardcoded strings
4. Update help command to use translations

Example usage in bot code:
```python
from bot.helper.ext_utils.translations import get_translation

# Get user's language from settings
user_lang = user_data.get('language', 'en')

# Use translation
help_text = get_translation('help_string', lang=user_lang, 
                            MirrorCommand=BotCommands.MirrorCommand[0],
                            LeechCommand=BotCommands.LeechCommand[0])
```

## Future Enhancements

Consider these improvements:
- Auto-detect user language from Telegram settings
- Crowdin or Weblate integration for community translations
- Partial translations with fallback to English
- Language-specific date/time formatting
- RTL (Right-to-Left) support for Arabic, Hebrew, etc.
