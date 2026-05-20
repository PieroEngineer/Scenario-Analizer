import textwrap

def wrap_label(label: str, width= 30):
    wrapped_label = '\n'.join(textwrap.wrap(label, width=width, break_long_words=False))
    print(f'🔎  Wrapped label: {wrapped_label}\n')
    return wrapped_label

def sp_download_link_generator(line_type: str, filename: str):
    url_base = r''
    folder_part = r''
    post_part = r''
    final_part = r''
    
    file_extension = r'.xlsx'
    line_str = '-'
    extra_prefix = r''
    match line_type:
        case 'pf':
            line_str = r''
            relative_subfolder = r''
            filename_path = filename.replace(' ', '').replace('-', '')
            file_extension = r''
            relative_subfolder_2 = r''
            
        case 'pit':
            relative_subfolder = r''
            filename_path = filename.replace(' ', '')
            relative_subfolder_2 = r''
            
        case 'tr':
            relative_subfolder = r''
            filename_path = r''
            extra_prefix = r''
            relative_subfolder_2 = r''

    return url_base + line_str + folder_part + relative_subfolder + filename_path + file_extension + post_part + extra_prefix + relative_subfolder_2 + final_part

