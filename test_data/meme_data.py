def get_meme_data():
    return {
        'text': 'Test meme by Egor',
        'url': 'https://example.com/meme.jpg',
        'tags': ['test', 'automation'],
        'info': {
            'author': 'Egor',
            'purpose': 'API testing'
        }
    }


def get_updated_meme_data(meme_id):
    return {
        'id': meme_id,
        'text': 'Updated test meme by Egor',
        'url': 'https://example.com/updated_meme.jpg',
        'tags': ['updated', 'automation'],
        'info': {
            'author': 'Egor',
            'purpose': 'Update API testing'
        }
    }
