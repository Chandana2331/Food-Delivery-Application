function addToCartAJAX(itemId, url, options, callback) {
    $.ajax({
        url: url,
        type: "POST",
        data: {
            'item_id': itemId,
            'options[]': options
        },
        success: function (response) {
            if (response.status === 'success') {
                callback(response);
            }
        }
    });
}

function updateCartAJAX(itemId, action, url, callback) {
    $.ajax({
        url: url,
        type: "POST",
        data: {
            'item_id': itemId,
            'action': action
        },
        success: function (response) {
            if (response.status === 'success') {
                callback(response);
            }
        }
    });
}
