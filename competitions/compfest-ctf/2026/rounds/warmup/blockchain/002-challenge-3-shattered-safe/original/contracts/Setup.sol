// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

import "./ShatteredSafe.sol";

contract Setup {
    ShatteredSafe public safe;

    constructor() payable {
        require(msg.value == 10 ether, "Must deploy with 10 ether");
        safe = new ShatteredSafe();
        
        safe.deposit{value: 10 ether}();
    }

    function isSolved() public view returns (bool) {
        return address(safe).balance == 0;
    }
}
