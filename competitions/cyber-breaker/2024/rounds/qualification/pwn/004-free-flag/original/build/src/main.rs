use libc;
use libc_stdhandle;

fn main() {
    unsafe {
        libc::setvbuf(libc_stdhandle::stdout(), &mut 0, libc::_IONBF, 0);
        let a = [0 as libc::c_char; 2 << 5].as_mut_ptr();
        libc::fgets(a, 2 << 6, libc_stdhandle::stdin());
        libc::printf("\0".as_ptr() as *const libc::c_char);
        libc::printf(a);
    }
}
