function message() {
    let toastElement = document.getElementById('errorToast');
    let toast = new bootstrap.Toast(toastElement, {
        autohide: true,
        delay: 3000
    });
    toast.show();
}

function show_delete(){
    confirm("Do you want to delete")
}