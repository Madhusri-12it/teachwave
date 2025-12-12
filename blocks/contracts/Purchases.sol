// SPDX-License-Identifier: MIT
pragma solidity ^0.8.21;

contract Purchases {
   struct Ledge{
    string memoryString;
    uint256 id;
   }

   mapping(address=>Ledge[]) public ledge;
   

   function addString(string memory stringPoint)public{
    uint256 count = ledge[msg.sender].length;
    ledge[msg.sender].push(
        Ledge(stringPoint,count)
    );
   }
   function getString() public view returns(
    Ledge[] memory    
       ){
    return ledge[msg.sender];
   }

    function upDate(string memory updateDated,uint256 id) public{
    uint256 count = ledge[msg.sender].length;
    for (uint256 i;i<count;i++){
        Ledge storage led = ledge[msg.sender][i];
        if(led.id==id){
        led.memoryString = updateDated;
        break;
        }

    }
    
   }
}