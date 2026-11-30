// SPDX-License-Identifier: MIT
pragma solidity ^0.7.6;

import "./PiggybankToken.sol";

contract Setup {
    PiggybankToken public token;
    address public player;

    constructor() {
        token = new PiggybankToken();
    }

    function setPlayer(address _player) public {
        require(player == address(0), "Player already set");
        player = _player;
    }

    function isSolved() public view returns (bool) {
        return token.balanceOf(player) > 1000 * 10**18;
    }
}
